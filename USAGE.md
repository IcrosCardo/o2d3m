# Uso de o2d3m

Convertidor de Wavefront OBJ → mapa Doom 3 (`.map`).

## Requisitos

- Compilador C++11
- Qt 5 o superior

## Compilación

```bash
mkdir build
cd build
qmake ..
make
```

El binario queda en `build/o2d3m`.

## Uso básico

```bash
./build/o2d3m -o salida.map entrada.obj
```

### Opciones

| Opción | Descripción | Valor por defecto |
|--------|-------------|-------------------|
| `-o`, `--output` | Archivo de salida `.map` | stdout |
| `-s`, `--scale` | Factor de escala | 32.0 |
| `-m`, `--material` | Material Doom por defecto | `textures/base_floor/squaretile` |
| `--no-weapons` | Añade `"no_Weapons" "1"` al worldspawn | — |
| `--no-monster-attack` | Pone `team 0` en entidades monstruo | — |
| `-w`, `--watch` | Vigila el OBJ y reconvierte al cambiar | — |

## Convenciones de nombres en el OBJ

Cada objeto (`o nombre`) se procesa de forma independiente.

### Brushes de mundo (worldspawn)

Cualquier objeto cuyo nombre **no** empiece por `class_` se convierte en uno o varios brushes del worldspawn.

### Entidades

Si el nombre empieza por `class_`, se trata como entidad:

| Prefijo / patrón | Resultado |
|-------------------|-----------|
| `class_light` | Entidad `light` (radio calculado desde el AABB) |
| `class_light_no_shadows` | Light con `noshadows 1` |
| `class_monster_imp` | Entidad monstruo (usa la normal de la primera cara como ángulo) |
| `class_func_plat` | `func_plat` (altura y velocidad desde el origen Z) |
| `class_func_door` | `func_door` |
| `class_xxx_target_nombre` | Añade clave `target` |
| `class_xxx_model_nombre` | Añade clave `model` |

**Importante**: si el mesh tiene exactamente **2 caras** (`isPlane()`), se trata como entidad de punto (sin brushes). Si tiene más caras, se genera una brush entity.

## Ejemplo incluido

```bash
./build/o2d3m --no-monster-attack -o example/base/maps/example.map example/src/example.obj

# Probar con dhewm3
dhewm3 +set fs_savepath example +disconnect +dmap example +map example
```

## Notas importantes

- Los vértices se voltean en YZ (convención típica Blender → Doom).
- Solo se leen `o`, `v`, `f` y `usemtl`. Se ignoran normales, UVs y archivos `.mtl`.
- La generación de brushes toma **una de cada dos caras**. Funciona bien con mallas specially authored (doble cara o extruidas), pero puede producir huecos con mallas trianguladas normales.
- El UV de textura es fijo estilo Quake (`0.03125` ≈ 32 unidades por textura).
- Ideal para **blockout rápido**, no para geometría final detallada.

## Flujo con Blender 3.6

Ver la guía completa en **[BLENDER.md](BLENDER.md)** (configuración de exportación, convenciones, script de ayuda y limitaciones).

Resumen rápido:
1. Modela en Blender.
2. Nombra objetos con prefijo `class_` para entidades.
3. Exporta OBJ (Forward -Y o Y, Up Z, Apply Modifiers).
4. Convierte con o2d3m.
5. `dmap` + prueba en dhewm3.
6. Retoca en DarkRadiant si hace falta.
