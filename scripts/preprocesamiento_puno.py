"""
Preprocesamiento geoespacial de instituciones educativas del departamento de Puno.

Curso: Ciencia de Datos - Universidad Nacional del Altiplano (UNA Puno)
Estudiante: Brayan Huaycani Cartagena
Docente: Ing. Pablo Cesar Tapia Catacora

Descripción:
    1. Carga el dataset nacional de infraestructura educativa (education_facilities.gpkg).
    2. Filtra los registros correspondientes al departamento de Puno (adm1_name == 'Puno').
    3. Selecciona las variables relevantes e imputa valores faltantes en 'name' y 'amenity'.
    4. Normaliza geometrías mixtas (Puntos + Polígonos) calculando centroides precisos
       en la proyección métrica WGS 84 / UTM Zona 19S (EPSG:32719) y reproyectando a EPSG:4326.
    5. Exporta la capa limpia a data/processed/instituciones_educativas_puno_limpio.gpkg.
"""

from pathlib import Path
import geopandas as gpd


def main() -> None:
    base_dir = Path(__file__).resolve().parent.parent
    input_path = base_dir / "data" / "raw" / "education_facilities.gpkg"
    output_path = (
        base_dir / "data" / "processed" / "instituciones_educativas_puno_limpio.gpkg"
    )

    # Respaldo por si se ejecuta directamente con archivos en el directorio actual
    if not input_path.exists() and Path("education_facilities.gpkg").exists():
        input_path = Path("education_facilities.gpkg")
        output_path = Path("instituciones_educativas_puno_limpio.gpkg")

    print(f"[1/5] Cargando dataset original: {input_path}")
    gdf = gpd.read_file(input_path, layer="education_facilities")
    print(f"      Registros nacionales cargados: {len(gdf):,}")

    print("[2/5] Filtrando exclusivamente al departamento de Puno...")
    gdf_dep = gdf[gdf["adm1_name"] == "Puno"].copy()
    print(f"      Registros en Puno: {len(gdf_dep):,}")

    print("[3/5] Seleccionando columnas relevantes e imputando valores nulos...")
    cols = [
        "id",
        "name",
        "amenity",
        "operator_type",
        "addr_full",
        "adm1_name",
        "adm2_name",
        "adm3_name",
        "geometry",
    ]
    gdf_dep = gdf_dep[cols]
    gdf_dep["name"] = gdf_dep["name"].fillna("Sin nombre")
    gdf_dep["amenity"] = gdf_dep["amenity"].fillna("other")

    print("[4/5] Normalizando geometrías mixtas a centroides en UTM 19S (EPSG:32719)...")
    gdf_dep["geometry"] = (
        gdf_dep.to_crs(epsg=32719).geometry.centroid.to_crs(epsg=4326)
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    print(f"[5/5] Exportando dataset preprocesado a: {output_path}")
    gdf_dep.to_file(output_path, layer="ie_puno", driver="GPKG")

    print("\nResumen por categoría educativa (amenity):")
    print(gdf_dep["amenity"].value_counts())
    print("\nPreprocesamiento finalizado correctamente.")


if __name__ == "__main__":
    main()
