"""
models/elasticity_model.py
Módulo de Elasticidad Comercial – PharmaLife Q1 2026
Eunoia Consulting · Fayder Arroyo Herazo · 2026

Concepto:
    Mide qué tanto responden las ventas reales al nivel de meta asignada
    (proxy del esfuerzo / presión comercial).

    Elasticidad = (ΔVentas% / ΔMeta%) = β₁ · (Meta_mean / Ventas_mean)

    Si e > 1: el equipo comercial es muy responsivo (elástico)
    Si e < 1: las ventas responden menos que proporcionalmente a la meta (inelástico)
    Si e ≈ 1: respuesta unitaria
"""

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
from scipy import stats
import warnings
warnings.filterwarnings("ignore")


def compute_elasticity(df_trx: pd.DataFrame) -> dict:
    """
    Calcula la elasticidad comercial OLS (Ordinary Least Squares) para
    la relación Meta → Ventas Reales en Q1 2026.

    Args:
        df_trx: DataFrame de transacciones con columnas ventas_real_cop, meta_cop

    Returns:
        dict con:
            - elasticity_coef: coeficiente de elasticidad
            - beta_0, beta_1: intercepto y pendiente del modelo OLS
            - r_squared: R² del modelo
            - p_value: p-valor de la pendiente
            - interpretation: texto ejecutivo de la interpretación
            - df_fitted: DataFrame con valores predichos
    """
    X = df_trx["meta_cop"].values.reshape(-1, 1)
    y = df_trx["ventas_real_cop"].values

    # OLS con statsmodels para obtener p-valores
    from sklearn.linear_model import LinearRegression
    model = LinearRegression()
    model.fit(X, y)

    beta_0 = model.intercept_
    beta_1 = model.coef_[0]

    y_pred = model.predict(X)
    ss_res = np.sum((y - y_pred) ** 2)
    ss_tot = np.sum((y - np.mean(y)) ** 2)
    r_squared = 1 - (ss_res / ss_tot)

    # Elasticidad puntual en la media
    meta_mean   = np.mean(df_trx["meta_cop"])
    ventas_mean = np.mean(df_trx["ventas_real_cop"])
    elasticity  = beta_1 * (meta_mean / ventas_mean)

    # p-valor via t-test manual
    n = len(y)
    k = 1
    mse = ss_res / (n - k - 1)
    se_beta1 = np.sqrt(mse / np.sum((X.flatten() - X.mean()) ** 2))
    t_stat   = beta_1 / se_beta1
    p_value  = 2 * (1 - stats.t.cdf(abs(t_stat), df=n - k - 1))

    # Interpretación ejecutiva
    if elasticity > 1.0:
        interp = f"Alta elasticidad ({elasticity:.2f}): el equipo responde MÁS que proporcionalmente al nivel de meta. Subir metas genera crecimiento acelerado."
    elif elasticity > 0.7:
        interp = f"Elasticidad moderada ({elasticity:.2f}): por cada 1% de incremento en la meta, las ventas crecen ~{elasticity:.0%}. Relación saludable."
    else:
        interp = f"Baja elasticidad ({elasticity:.2f}): metas muy altas generan rendimientos decrecientes. Revisar capacidad operativa del equipo."

    df_fitted = df_trx.copy()
    df_fitted["ventas_predichas"] = y_pred
    df_fitted["residual"] = y - y_pred

    return {
        "elasticity_coef": round(elasticity, 4),
        "beta_0": round(beta_0, 2),
        "beta_1": round(beta_1, 4),
        "r_squared": round(r_squared, 4),
        "p_value": round(p_value, 6),
        "interpretation": interp,
        "model": model,
        "df_fitted": df_fitted,
        "meta_mean": meta_mean,
        "ventas_mean": ventas_mean,
    }


def simulate_elasticity(
    result: dict,
    delta_meta_pct: float,
    vendedor: str = None,
    df_trx: pd.DataFrame = None,
) -> dict:
    """
    Simulador interactivo: dado un cambio % en la meta, proyecta las ventas.

    Args:
        result:          Output de compute_elasticity()
        delta_meta_pct:  Cambio porcentual en la meta (ej: 10 para +10%)
        vendedor:        Código de vendedor (opcional, para simulación individual)
        df_trx:          DataFrame de transacciones (necesario si vendedor != None)

    Returns:
        dict con ventas_actuales, ventas_proyectadas, incremento_cop, incremento_pct
    """
    elasticity = result["elasticity_coef"]
    beta_0     = result["beta_0"]
    beta_1     = result["beta_1"]

    if vendedor and df_trx is not None:
        # Simulación para vendedor específico
        vendor_data = df_trx[df_trx["cod_vendedor"] == vendedor]
        if vendor_data.empty:
            return {"error": f"Vendedor {vendedor} no encontrado"}
        current_meta   = vendor_data["meta_cop"].sum()
        current_ventas = vendor_data["ventas_real_cop"].sum()
    else:
        # Simulación global
        current_meta   = result["meta_mean"]
        current_ventas = result["ventas_mean"]

    # Nueva meta
    new_meta = current_meta * (1 + delta_meta_pct / 100)

    # Proyección con modelo OLS
    projected_ventas = beta_0 + beta_1 * new_meta

    # Alternativa: usar elasticidad directa
    projected_ventas_elasticity = current_ventas * (1 + elasticity * (delta_meta_pct / 100))

    # Promedio ponderado de ambos enfoques (OLS 60% + Elasticidad 40%)
    final_projection = 0.60 * projected_ventas + 0.40 * projected_ventas_elasticity

    return {
        "vendedor": vendedor or "Global",
        "delta_meta_pct": delta_meta_pct,
        "meta_actual_cop": round(current_meta),
        "meta_nueva_cop": round(new_meta),
        "ventas_actuales_cop": round(current_ventas),
        "ventas_proyectadas_cop": round(final_projection),
        "incremento_cop": round(final_projection - current_ventas),
        "incremento_pct": round(((final_projection - current_ventas) / current_ventas) * 100, 2),
        "elasticity_used": elasticity,
    }


def build_elasticity_curve(result: dict, meta_base: float) -> pd.DataFrame:
    """
    Construye la curva de elasticidad para graficar: variaciones de meta del -30% al +50%.
    """
    beta_0 = result["beta_0"]
    beta_1 = result["beta_1"]
    elasticity = result["elasticity_coef"]
    ventas_base = result["ventas_mean"]

    deltas = np.arange(-30, 51, 5)
    rows = []
    for d in deltas:
        new_meta = meta_base * (1 + d / 100)
        proj_ols = max(beta_0 + beta_1 * new_meta, 0)
        proj_elas = ventas_base * (1 + elasticity * (d / 100))
        final = 0.60 * proj_ols + 0.40 * proj_elas
        rows.append({
            "delta_pct": d,
            "meta_cop": round(new_meta),
            "ventas_proyectadas_cop": round(max(final, 0)),
            "cumplimiento_pct": round((final / new_meta) * 100, 1) if new_meta > 0 else 0,
        })
    return pd.DataFrame(rows)
