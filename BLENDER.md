# Usar o2d3m con Blender 3.6

Guía práctica para exportar desde Blender 3.6 y convertir a mapas Doom 3 con o2d3m.

## 1. Configuración recomendada de exportación OBJ

En Blender 3.6: `File → Export → Wavefront (.obj)`

**Ajustes clave** (abre el panel lateral con `N` si no lo ves):

| Opción | Valor recomendado | Notas |
|--------|-------------------|-------|
| **Include** | Selected Objects (o All) | Según lo que quieras exportar |
| **Scale** | 1.0 | Ajusta con `--scale` de o2d3m si es necesario |
| **Forward** | `-Y Forward` o `Y Forward` | Prueba ambas. o2d3m hace `flipYZ` |
| **Up** | `Z Up` | Coincide con Doom 3 |
| **Geometry** | Apply Modifiers ✓ | Para que solidify, array, etc. se apliquen |
| | Triangulate ✗ (desmarcado) | Mejor dejar quads si es posible |
| | UV Coordinates ✓ | Aunque o2d3m no los usa, no molesta |
| | Normals ✗ | o2d3m calcula las suyas |
| **Materials** | Write Materials ✗ | o2d3m ignora el `.mtl` |

> **Consejo**: guarda un preset de exportación llamado "o2d3m".

### Escala y unidades

- Blender por defecto usa metros.
- Doom 3 usa unidades donde 1 unidad ≈ 1 pulgada (aprox. 0.0254 m), pero en práctica se suele modelar a escala y luego escalar.
- `--scale 32` (default) funciona bien si modelas en metros y quieres un tamaño razonable.
- Prueba con un cubo de 1×1×1 y ajusta.

## 2. Convenciones de nombres de objetos

Nombra los objetos en Blender **antes** de exportar:

| Nombre del objeto en Blender | Resultado en el .map |
|------------------------------|----------------------|
| `floor` | Brush de worldspawn |
| `wall_01` | Brush de worldspawn |
| `class_light` | Entidad `light` |
| `class_light_no_shadows` | Light sin sombras |
| `class_monster_imp` | Monstruo (orientación desde la normal) |
| `class_func_door` | `func_door` |
| `class_player_start` | `info_player_start` (si es plano de 2 caras) |

**Para entidades de punto** (lights, monstruos, player starts):
- Crea un plano o un objeto muy simple con exactamente **2 caras** (un quad o dos tris).
- O usa un Empty y conviértelo a mesh de 2 caras.

**Para brush entities** (func_static, func_plat, etc.):
- Usa el mesh completo (más de 2 caras).

## 3. Flujo de trabajo recomendado

1. Modela el blockout en Blender.
2. Nombra objetos según las convenciones.
3. Selecciona lo que quieres exportar.
4. Exporta como OBJ con el preset "o2d3m".
5. Convierte:
   ```bash
   ./build/o2d3m -o maps/mi_mapa.map mi_export.obj
   ```
6. Compila y prueba:
   ```bash
   dhewm3 +set fs_savepath . +dmap mi_mapa +map mi_mapa
   ```
7. Retoca en DarkRadiant si es necesario.

## 4. Limitaciones importantes

- **Brushes incompletos**: o2d3m toma una de cada dos caras. Para mejores resultados:
  - Usa `Solidify` modifier en Blender para dar grosor real a las paredes.
  - O modela con caras dobles.
- No respeta UVs del OBJ (usa UV fijo estilo Quake).
- Ideal solo para **blockout rápido**, no para geometría final.

## 5. Alternativa más potente

Existe el addon **[io_export_qmap](https://github.com/c-d-a/io_export_qmap)** que exporta directamente a `.map` desde Blender (soporta Doom 3, Quake 3, etc.). Es más completo para este flujo. o2d3m es útil si ya tienes OBJs o quieres un conversor simple.

## Script de ayuda

Ver `blender/o2d3m_helper.py` para un script que puede renombrar objetos y facilitar la exportación.
