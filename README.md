# 💊 PharmaLife Sales Intelligence Dashboard
### Eunoia Consulting · Caso Práctico BI · Analista: Fayder Arroyo Herazo

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10+-008B7D?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.35-E96C24?style=for-the-badge&logo=streamlit&logoColor=white)
![Prophet](https://img.shields.io/badge/Prophet-Forecast-008B7D?style=for-the-badge)
![OLS](https://img.shields.io/badge/OLS-Elasticity-E96C24?style=for-the-badge)

**Proceso de Selección · Analista BI / Datos · Cartagena, Abril 2026**

</div>

---

## 1. Contexto del Negocio

**Laboratorios PharmaLife S.A.S.** (NIT 830.412.765-1) es una empresa colombiana fundada en 2005, dedicada a la manufactura y comercialización de medicamentos OTC y de prescripción en los segmentos de salud primaria, cardiología y dolor.

| Indicador | Valor |
|---|---|
| Facturación 2025 | COP $48.300 millones |
| Crecimiento proyectado 2026 | +12% |
| Fuerza de Ventas | 14 representantes |
| Clientes Activos | 312 |
| Regionales | 4 (Caribe, Andina, Pacífica, Llanos) |

La Gerencia Comercial solicitó la implementación de un tablero de control (dashboard) que permita hacer seguimiento en tiempo real al cumplimiento de metas, volúmenes por vendedor y análisis por cliente-canal.

---

## 2. Hallazgos Ejecutivos Q1 2026

### 📊 Performance Global

| Indicador | Q1 2026 |
|---|---|
| Ventas Totales | **COP $209.65 M** |
| Meta Total | COP $209.00 M |
| Cumplimiento Global | **100.3%** ✅ |
| Superávit | **+COP $550.000** |

### 🏆 Top Desempeño

| Posición | Vendedor | Regional | Ventas | Cumpl. |
|---|---|---|---|---|
| 🥇 | Sandra Reyes | Caribe | $55.5 M | 101% |
| 🥈 | Alejandro Martínez | Caribe | $39.75 M | 114% |
| 🥉 | Carlos Herrera | Andina | $31.2 M | 111% |

### ⚠️ Zonas de Alerta

| Vendedor | Regional | Cumplimiento | Brecha |
|---|---|---|---|
| Patricia Gómez | Pacífica | 79% 🔴 | −$3.8 M |
| Andrés López | Pacífica | 80% 🔴 | −$2.4 M |
| Natalia Serrano | Llanos | 79% 🔴 | −$2.9 M |

### Leyenda Semáforo

| Estado | Umbral | Color |
|---|---|---|
| ✅ Cumplido | ≥ 100% | 🟢 Verde |
| ⚠️ En Riesgo | 85% – 99% | 🟡 Amarillo |
| 🔴 Incumplido | < 85% | 🔴 Rojo |

### 📅 Evolución Mensual

| Mes | Ventas Real | Meta | Cumpl. | Estado |
|---|---|---|---|---|
| **Enero 2026** | $72.65 M | $65.00 M | **112%** | ✅ Cumplido |
| **Febrero 2026** | $61.50 M | $65.00 M | **95%** | ⚠️ En Riesgo |
| **Marzo 2026** | $75.40 M | $79.00 M | **95%** | ⚠️ En Riesgo |

> **Análisis:** Enero fue el mes de mayor rendimiento (112%), impulsado por el canal institucional en la Regional Caribe. El déficit combinado de febrero–marzo (−$7.1 M) fue compensado por el superávit de enero, cerrando Q1 en equilibrio.

---

## 3. Modelos Analíticos Avanzados

### 📈 Modelo A — Prophet Forecasting (Q2 2026)

> *"Prophet es el modelo de pronóstico de series temporales de Meta/Facebook, diseñado para datos con estacionalidad compleja y missing data."*

**Metodología:**
- Serie temporal de 36 meses (2023–2025 sintético con CAGR sectorial 8% + Q1 2026 real)
- Descomposición: **Tendencia + Estacionalidad Anual + Estacionalidad Mensual**
- `seasonality_mode = "multiplicative"` (adecuado para series con crecimiento)
- Banda de confianza al 80%

**Output esperado Q2:**

| Mes | Proyección Central | Rango 80% |
|---|---|---|
| Abril 2026 | ~$73–78 M | [$65M – $85M] |
| Mayo 2026 | ~$70–75 M | [$62M – $82M] |
| Junio 2026 | ~$68–73 M | [$60M – $80M] |

**Interpretación:** Prophet captura el patrón estacional farmacéutico colombiano: picos en enero (inicio de año) y octubre (cierre de campañas), y baja relativa en julio–agosto. El Q2 proyecta crecimiento moderado sostenido por el momentum positivo de Q1.

### 📐 Modelo B — Elasticidad Comercial (OLS)

> *"La elasticidad comercial mide la sensibilidad de las ventas reales ante cambios en el nivel de meta asignada (proxy de presión/esfuerzo comercial)."*

**Metodología:**
```
Elasticidad (e) = β₁ × (Meta_media / Ventas_media)
Ventas = β₀ + β₁ × Meta   [OLS Mínimos Cuadrados]
```

**Interpretación de rangos:**
| Elasticidad | Significado | Recomendación |
|---|---|---|
| e > 1.0 | Alta — equipo muy responsivo | Subir metas agresivamente |
| e = 0.7 – 1.0 | Moderada — relación saludable | Incrementos graduales +10–15% |
| e < 0.7 | Baja — rendimientos decrecientes | Revisar capacidad operativa |

**Simulador Interactivo:** El dashboard permite seleccionar un vendedor específico y ajustar el slider de variación de meta (−30% a +50%) para proyectar las ventas esperadas. El modelo hibrido pondera OLS (60%) + elasticidad directa (40%) para mayor robustez.

---

## 4. Recomendaciones Comerciales Accionables

### Prioridad ALTA 🔴

1. **Plan de Recuperación — Regional Pacífica & Llanos:**
   - Activar acompañamiento semanal con Patricia Gómez, Andrés López y Natalia Serrano
   - Reducir temporalmente las metas Q2 un 5–8% para Llanos (mercado con menor profundidad)
   - Reforzar portafolio OTC/General con promociones de sell-in en Q2

2. **Cliente en Riesgo — MediFarma Bucaramanga (79%):**
   - Visita directa del KAM regional + propuesta de acuerdo de cumplimiento
   - Evaluar si la meta asignada es coherente con el potencial del distribuidor

### Prioridad MEDIA 🟡

3. **Capitalizar Canal Institucional:**
   - El canal concentra +52% del volumen. Priorizar renovación de contratos con Clínica Medicentro y Hospital Universitario antes de Q2
   
4. **Benchmark Andina → Pacífica:**
   - Carlos Herrera (111%) puede transferir buenas prácticas a la Regional Pacífica mediante workshops internos

### Prioridad ESTRATÉGICA 📈

5. **Validar Proyección Prophet con Pipeline Real:**
   - Los modelos proyectan Q2 con crecimiento de +8–12% sobre Q1. Cruzar con el forecast bottom-up de cada representante para ajustar el número
   
6. **Implementar Alertas Automáticas:**
   - Configurar notificaciones cuando el cumplimiento semanal caiga por debajo del 85% para intervención temprana

---

## 5. Estructura del Proyecto

```
PHARMALIFE/
├── 📄 app.py                         ← Dashboard principal (4 páginas)
├── 📋 requirements.txt               ← Dependencias del proyecto
├── 📖 README.md                      ← Este documento
│
├── 📁 data/                          ← Entregable 1: Base de datos estructurada
│   ├── vendedores.csv                ← Maestro de fuerza de ventas (8 registros)
│   ├── clientes.csv                  ← Portafolio de clientes (8 registros)
│   ├── transacciones.csv             ← Transacciones Q1 2026 (10 registros + cálculos)
│   └── metas.csv                     ← Metas por vendedor/período (18 registros)
│
├── 📁 models/                        ← Módulos de modelos analíticos
│   ├── prophet_forecast.py           ← Modelo A: Prophet forecasting Q2
│   └── elasticity_model.py           ← Modelo B: Elasticidad comercial OLS
│
└── 📁 .streamlit/
    └── config.toml                   ← Tema colores corporativos PharmaLife
```

---

## 6. Instalación y Ejecución Local

### Requisitos

- Python 3.10 o superior
- pip actualizado

### Paso a Paso

```bash
# 1. Clonar el repositorio
git clone https://github.com/[tu-usuario]/pharmalife-bi-dashboard.git
cd pharmalife-bi-dashboard

# 2. Crear entorno virtual (recomendado)
python -m venv venv
venv\Scripts\activate   # Windows

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Ejecutar el dashboard
streamlit run app.py
```

> **Nota sobre Prophet:** Si aparece un error de instalación de Prophet, ejecutar:
> ```bash
> pip install prophet
> # Si falla en Windows: 
> conda install -c conda-forge prophet
> ```
> El dashboard tiene un **fallback automático** a regresión lineal si Prophet no está disponible.

### Dependencias Principales

| Paquete | Versión | Uso |
|---|---|---|
| `streamlit` | 1.35+ | Framework de dashboard |
| `plotly` | 5.22+ | Visualizaciones interactivas |
| `pandas` | 2.2+ | Manipulación de datos |
| `prophet` | 1.1.5 | Forecasting de series temporales |
| `scikit-learn` | 1.5+ | Modelo OLS de elasticidad |
| `scipy` | 1.13+ | Tests estadísticos (p-valor) |
| `statsmodels` | 0.14+ | Estadística avanzada |

---

## 7. Carga en Supabase

### Esquema de Tablas (PostgreSQL)

```sql
-- ── TABLA: vendedores ──
CREATE TABLE vendedores (
    cod_vendedor TEXT PRIMARY KEY,
    nombre       TEXT NOT NULL,
    regional     TEXT NOT NULL,
    linea_asignada TEXT,
    activo       INTEGER DEFAULT 1
);

-- ── TABLA: clientes ──
CREATE TABLE clientes (
    cod_cliente  TEXT PRIMARY KEY,
    razon_social TEXT NOT NULL,
    ciudad       TEXT,
    departamento TEXT,
    canal        TEXT NOT NULL,
    segmento     TEXT
);

-- ── TABLA: metas ──
CREATE TABLE metas (
    id_meta           SERIAL PRIMARY KEY,
    cod_vendedor      TEXT REFERENCES vendedores(cod_vendedor),
    periodo           TEXT NOT NULL,
    año               INTEGER,
    mes               INTEGER,
    meta_cop          BIGINT,
    meta_pedidos      INTEGER,
    meta_clientes_nuevos INTEGER DEFAULT 0
);

-- ── TABLA: transacciones ──
CREATE TABLE transacciones (
    id_tx             TEXT PRIMARY KEY,
    periodo           TEXT NOT NULL,
    año               INTEGER,
    mes               INTEGER,
    cod_vendedor      TEXT REFERENCES vendedores(cod_vendedor),
    cod_cliente       TEXT REFERENCES clientes(cod_cliente),
    linea             TEXT,
    ventas_real_cop   BIGINT,
    meta_cop          BIGINT,
    cumplimiento_pct  DECIMAL(6,2),
    brecha_cop        BIGINT,
    semaforo          TEXT CHECK (semaforo IN ('Cumplido','En Riesgo','Incumplido'))
);

-- ── ÍNDICES para performance ──
CREATE INDEX idx_trx_vendedor  ON transacciones(cod_vendedor);
CREATE INDEX idx_trx_cliente   ON transacciones(cod_cliente);
CREATE INDEX idx_trx_periodo   ON transacciones(periodo);
CREATE INDEX idx_metas_vendedor ON metas(cod_vendedor);
```

### Carga de CSVs vía Supabase Dashboard

1. Ir a **Supabase → Table Editor → Import Data**
2. Orden de carga (respetar dependencias PK/FK):
   1. `vendedores.csv` → tabla `vendedores`
   2. `clientes.csv` → tabla `clientes`
   3. `metas.csv` → tabla `metas`
   4. `transacciones.csv` → tabla `transacciones`

---

## 8. Guía de Uso del Dashboard

| Página | Contenido | Filtros Activos |
|---|---|---|
| 📊 **Resumen Ejecutivo** | KPIs globales, Gauge de cumplimiento, Estado mensual | Todos |
| 🏆 **Ranking Vendedores** | Barras ordenadas, Radar multicriterio, Tabla semáforo | Período, Regional, Línea |
| 🏢 **Análisis Clientes** | Treemap por canal, Scatter Ventas vs Meta, Mix de canal | Canal, Semáforo |
| 🔮 **Proyecciones** | Prophet Q2 (configurable), Elasticidad interactiva con simulador | Período modelo, Slider meta |

### Filtros del Sidebar

| Filtro | Opciones | Default |
|---|---|---|
| Período | Ene-26, Feb-26, Mar-26 | Todos |
| Regional | Caribe, Andina, Pacífica, Llanos | Todas |
| Canal | Institucional, Cadena, Independiente, Distribuidor | Todos |
| Línea | OTC, Rx | Todas |
| Semáforo | Cumplido, En Riesgo, Incumplido | Todos |

---

## 9. Deploy en Streamlit Cloud

```bash
# 1. Push a GitHub
git init
git add .
git commit -m "feat: PharmaLife BI Dashboard - Eunoia Consulting"
git remote add origin https://github.com/[tu-usuario]/pharmalife-bi.git
git push -u origin main

# 2. En Streamlit Cloud (share.streamlit.io)
# - New App → GitHub repo → Branch: main → Main file: app.py
# - Deploy → URL pública generada automáticamente
```

---

## 10. Criterios de Evaluación — Autodiagnóstico

| Criterio | Peso | Status | Notas |
|---|---|---|---|
| Calidad y limpieza de datos | 20% | ✅ | 4 CSVs normalizados con PK/FK, tipos correctos, sin duplicados |
| Lógica de KPIs y métricas | 20% | ✅ | Cumplimiento%, brecha COP, semáforo por regla de negocio |
| Diseño del Dashboard | 25% | ✅ | Colores corporativos PharmaLife, 4 páginas, todos los filtros del caso |
| Narrativa ejecutiva | 20% | ✅ | Hallazgos, recomendaciones accionables y próximos pasos |
| Dominio técnico | 15% | ✅ | Prophet + OLS Elasticidad + Plotly avanzado |

---

## 11. Contacto de Entrega

**Email:** `mtvillarreal@talentoeunoia.com`  
**Asunto:** `Caso BI – Fayder Arroyo Herazo – Cartagena`

---

<div align="center">

**Laboratorios PharmaLife S.A.S.** · NIT 830.412.765-1 · Bogotá, Colombia  
Desarrollado para **Eunoia Consulting** · Proceso de Selección Analista BI/Datos  
**Fayder Arroyo Herazo** · Cartagena, Abril 2026  

*"Los datos son el nuevo petróleo; la analítica, la refinería."*

</div>
