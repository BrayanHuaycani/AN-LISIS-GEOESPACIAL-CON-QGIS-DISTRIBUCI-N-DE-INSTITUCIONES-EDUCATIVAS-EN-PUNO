# Análisis Geoespacial con QGIS: Distribución de Instituciones Educativas en Puno

Proyecto de análisis geoespacial desarrollado para el curso de **Ciencia de Datos** de la **Escuela Profesional de Ingeniería de Sistemas — Universidad Nacional del Altiplano (UNA Puno)**.

- **Estudiante:** Huaycani Cartagena Brayan
- **Docente:** Ing. Tapia Catacora Pablo Cesar
- **Ámbito de estudio:** Departamento de Puno, Perú (13 provincias y 109 distritos)
- **Herramientas:** Python (`GeoPandas`) y `QGIS`

---

## Descripción del Proyecto

Este repositorio contiene el flujo completo de preprocesamiento, estructuración de capas espaciales, geoprocesamiento vectorial y visualización cartográfica orientado a diagnosticar la **distribución territorial, concentración espacial y brechas de cobertura de las instituciones educativas en el departamento de Puno** (4,760 establecimientos filtrados y normalizados a partir de 91,386 registros a nivel nacional).

### Objetivos principales
1. **Preprocesar y normalizar** datasets geoespaciales abiertos de infraestructura educativa (`MINEDU / HOTOSM / HDX`), límites político-administrativos (`IGN / COD-AB`) e hidrografía (`Natural Earth`).
2. **Organizar capas temáticas en QGIS** incorporando conteos espaciales en polígonos (mapas coropléticos provincial y distrital) y estimación de densidad mediante mapas de calor.
3. **Evaluar la cobertura geográfica de la educación superior** (institutos, CETPRO y universidades) mediante áreas de influencia (*buffers* métricos de 20 km en proyección `WGS 84 / UTM Zona 19S - EPSG:32719`).

---

## Estructura de Archivos del Repositorio

```text
proyecto-geoespacial-educacion-puno/
├── data/
│   ├── raw/
│   │   ├── education_facilities.gpkg
│   │   ├── per_admin_boundaries.shp (+ archivos asociados: per_admin0..3)
│   │   └── ne_10m_lakes.shp (+ archivos asociados)
│   └── processed/
│       ├── instituciones_educativas_puno_limpio.gpkg
│       ├── provincias_puno_conteo.gpkg
│       ├── distritos_puno_conteo.gpkg
│       ├── educacion_superior_utm.gpkg
│       └── cobertura_superior_20km.gpkg
├── scripts/
│   └── preprocesamiento_puno.py
├── qgis/
│   ├── proyecto_educacion.qgz
│   └── MAPAS EXPORTADOS/
│       ├── 01_distribucion_ie_puno.png
│       ├── 02_coropletico_provincias.png
│       ├── 03_coropletico_distritos.png
│       ├── 04_mapa_calor_puno.png
│       ├── 05_cobertura_superior_20km.png
│       ├── 06_zoom_juliaca_san_roman.png
│       └── 07_zoom_ciudad_puno.png
├── docs/
│   └── INFORME_FINAL_UNIDAD_QGIS_PUNO.docx
└── README.md
```

---

## Fuentes de Datos Espaciales

| Dataset / Capa | Fuente | Formato | SRC Original | Uso en el proyecto |
| :--- | :--- | :--- | :--- | :--- |
| `education_facilities.gpkg` | HDX (OCHA) / HOTOSM — Base MINEDU | GeoPackage (`.gpkg`) | `EPSG:4326` | 91,386 registros de Perú filtrados a 4,760 instituciones educativas en Puno. |
| `per_admin0..3.shp` (`per_admin_boundaries`) | HDX (COD-AB Perú) / IGN | Shapefile (`.shp`) | `EPSG:4326` | Límites oficiales de provincias (`per_admin2`) y distritos (`per_admin3`) de Puno. |
| `ne_10m_lakes.shp` | Natural Earth Data (1:10m) | Shapefile (`.shp`) | `EPSG:4326` | Polígono hidrográfico del Lago Titicaca. |
| `POSITRON no label` | CartoDB / QuickMapServices | Teselas XYZ | `EPSG:3857` | Mapa base minimalista de contexto geográfico. |

---

## Principales Hallazgos

- **Composición por nivel educativo (4,760 registros en Puno):** Predominio de la educación básica con `2,619` colegios (`55.02 %`) y `1,865` jardines/inicial (`39.18 %`), frente a solo `48` establecimientos de educación superior (`29` institutos/CETPRO y `19` sedes universitarias, equivalentes al `1.01 %`).
- **Concentración provincial:** Tres provincias — **Puno (`636`)**, **San Román (`609`)** y **Azángaro (`600`)** — concentran el **`38.85 %`** de la infraestructura educativa departamental, mientras que **Yunguyo (`146`)**, **San Antonio de Putina (`151`)** y **Moho (`167`)** registran los menores totales.
- **Brechas distritales:** Marcado contraste entre polos urbanos como **Juliaca (`446`)** y **Puno (`244`)** frente a distritos rurales pequeños como **Cuturapi (`4`)**, **Vilavila (`4`)** y **San Antonio (`5`)**.
- **Cobertura de educación superior (Buffer 20 km):** El radio de influencia directa de 20 km evidencia una fuerte centralización en el eje **Juliaca–Puno**, dejando extensos sectores de **Carabaya, San Antonio de Putina, Moho y Lampa** fuera de cobertura cercana.

---

## Galería de Mapas Exportados

### 1. Distribución General de Instituciones Educativas
![Distribución general de IE en Puno](qgis/MAPAS%20EXPORTADOS/01_distribucion_ie_puno.png)

### 2. Mapa Coroplético Provincial
![Mapa coroplético por provincias](qgis/MAPAS%20EXPORTADOS/02_coropletico_provincias.png)

### 3. Mapa Coroplético Distrital
![Mapa coroplético por distritos](qgis/MAPAS%20EXPORTADOS/03_coropletico_distritos.png)

### 4. Mapa de Calor de Concentración Espacial
![Mapa de calor en Puno](qgis/MAPAS%20EXPORTADOS/04_mapa_calor_puno.png)

### 5. Cobertura de Educación Superior (Buffer de 20 km)
![Cobertura de educación superior 20 km](qgis/MAPAS%20EXPORTADOS/05_cobertura_superior_20km.png)

### 6. Acercamiento Urbano: Juliaca (San Román)
![Zoom Juliaca San Román](qgis/MAPAS%20EXPORTADOS/06_zoom_juliaca_san_roman.png)

### 7. Acercamiento Urbano: Ciudad de Puno
![Zoom Ciudad de Puno](qgis/MAPAS%20EXPORTADOS/07_zoom_ciudad_puno.png)

---

## Reproducción del Proyecto

### 1. Preprocesamiento en Python
```bash
pip install geopandas
python scripts/preprocesamiento_puno.py
```

### 2. Visualización en QGIS
1. Abrir `qgis/proyecto_educacion.qgz` en **QGIS 3.x**.
2. Todas las capas vectoriales están vinculadas con rutas relativas hacia `data/raw/` y `data/processed/`.
3. Consultar el documento completo con el análisis metodológico y cartográfico en [`docs/INFORME_FINAL_UNIDAD_QGIS_PUNO.docx`](docs/INFORME_FINAL_UNIDAD_QGIS_PUNO.docx).
