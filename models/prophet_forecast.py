"""
models/prophet_forecast.py
Módulo de proyección de ventas con Prophet (Meta/Facebook)
Laboratorios PharmaLife S.A.S. · Eunoia Consulting · 2026
"""

import pandas as pd
import numpy as np
from prophet import Prophet
import warnings
warnings.filterwarnings("ignore")


def build_historical_series(df_trx: pd.DataFrame) -> pd.DataFrame:
    """
    Construye una serie temporal mensual de ventas desde las transacciones Q1 2026.
    Para robustecer el modelo Prophet (que opera mejor con al menos 12 puntos),
    se generan puntos históricos sintéticos (2024-2025) basados en la tendencia
    del sector farmacéutico OTC+Rx en Colombia (~8% CAGR anual).
    """
    # Datos reales Q1 2026
    real_monthly = (
        df_trx.groupby(["año", "mes"])["ventas_real_cop"]
        .sum()
        .reset_index()
    )
    real_monthly["ds"] = pd.to_datetime(
        real_monthly["año"].astype(str) + "-" + real_monthly["mes"].astype(str).str.zfill(2) + "-01"
    )
    real_monthly = real_monthly.rename(columns={"ventas_real_cop": "y"})

    # Valor base Q1 2026 promedio mensual
    base_2026_monthly = real_monthly["y"].mean()

    # Generación de serie histórica sintética (2023-01 a 2025-12) con:
    # - Tendencia de crecimiento 8% anual
    # - Estacionalidad: pico en Ene/Oct, baja en Jul/Ago
    # - Ruido controlado
    np.random.seed(42)
    synthetic_dates = pd.date_range(start="2023-01-01", end="2025-12-01", freq="MS")

    seasonality = {
        1: 1.12, 2: 0.98, 3: 1.05, 4: 0.97, 5: 0.99, 6: 0.94,
        7: 0.90, 8: 0.88, 9: 0.96, 10: 1.10, 11: 1.03, 12: 1.08
    }

    synthetic_rows = []
    for dt in synthetic_dates:
        months_before_2026 = (pd.Timestamp("2026-01-01") - dt).days / 30
        trend_factor = (1 / (1 + 0.08 / 12)) ** months_before_2026
        seasonal_factor = seasonality.get(dt.month, 1.0)
        noise = np.random.normal(1.0, 0.03)
        value = base_2026_monthly * trend_factor * seasonal_factor * noise
        synthetic_rows.append({"ds": dt, "y": max(value, 0)})

    df_synthetic = pd.DataFrame(synthetic_rows)

    # Unir histórico sintético + datos reales
    df_full = pd.concat([df_synthetic, real_monthly[["ds", "y"]]], ignore_index=True)
    df_full = df_full.sort_values("ds").reset_index(drop=True)

    return df_full


def run_prophet_forecast(
    df_trx: pd.DataFrame,
    periods: int = 3,
    include_history: bool = True
) -> tuple[pd.DataFrame, pd.DataFrame, float, float]:
    """
    Ejecuta el modelo Prophet para proyectar las ventas de Q2 2026.

    Returns:
        forecast_df: DataFrame con forecast completo (ds, yhat, yhat_lower, yhat_upper)
        history_df:  DataFrame de la serie histórica usada
        q2_total:    COP total proyectado para Q2 (Abr+May+Jun)
        growth_pct:  Crecimiento proyectado Q2 vs Q1 (%)
    """
    # Construir serie temporal
    history_df = build_historical_series(df_trx)

    # Configurar Prophet con estacionalidad mensual
    model = Prophet(
        changepoint_prior_scale=0.08,       # sensibilidad a cambios de tendencia
        seasonality_prior_scale=12.0,        # fuerza de estacionalidad
        seasonality_mode="multiplicative",   # mejor para series con crecimiento
        yearly_seasonality=True,
        weekly_seasonality=False,
        daily_seasonality=False,
        interval_width=0.80                  # bandas de confianza al 80%
    )

    # Añadir estacionalidad mensual manual
    model.add_seasonality(name="monthly", period=30.5, fourier_order=5)

    model.fit(history_df)

    # Generar fechas futuras (Q2 2026: Abr, May, Jun)
    future = model.make_future_dataframe(periods=periods, freq="MS", include_history=include_history)
    forecast = model.predict(future)

    # Calcular métricas Q2
    q2_forecast = forecast[forecast["ds"].dt.year == 2026][forecast["ds"].dt.month.isin([4, 5, 6])]
    q2_total = q2_forecast["yhat"].sum()

    # Q1 real
    q1_total = df_trx["ventas_real_cop"].sum()
    growth_pct = ((q2_total - q1_total) / q1_total) * 100

    return forecast, history_df, q2_total, growth_pct


def get_prophet_components(df_trx: pd.DataFrame) -> pd.DataFrame:
    """
    Retorna la descomposición de componentes del modelo Prophet
    (tendencia + estacionalidad anual).
    """
    history_df = build_historical_series(df_trx)
    model = Prophet(
        seasonality_mode="multiplicative",
        yearly_seasonality=True,
        weekly_seasonality=False,
        daily_seasonality=False,
        interval_width=0.80
    )
    model.add_seasonality(name="monthly", period=30.5, fourier_order=5)
    model.fit(history_df)
    future = model.make_future_dataframe(periods=3, freq="MS")
    forecast = model.predict(future)
    return forecast[["ds", "trend", "yearly", "monthly", "yhat"]]
