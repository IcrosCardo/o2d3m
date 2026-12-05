# o2d3m Blender 3.6 Helper
# Ejecutar en el Text Editor de Blender o como addon.
# Ayuda a preparar objetos para exportación a o2d3m.

import bpy

def rename_selected_for_entity(classname):
    """Renombra los objetos seleccionados a class_<classname>"""
    for obj in bpy.context.selected_objects:
        if obj.type == 'MESH':
            obj.name = f"class_{classname}"
            print(f"Renombrado: {obj.name}")

def create_point_entity(classname, location=(0,0,0)):
    """Crea un plano simple de 2 caras para entidad de punto"""
    bpy.ops.mesh.primitive_plane_add(size=0.1, location=location)
    obj = bpy.context.active_object
    obj.name = f"class_{classname}"
    # Asegurar que tenga exactamente 2 caras (el plane ya las tiene)
    print(f"Creada entidad de punto: {obj.name}")
    return obj

def prepare_for_export():
    """Aplica transforms y asegura nombres limpios"""
    for obj in bpy.context.selected_objects:
        if obj.type == 'MESH':
            bpy.context.view_layer.objects.active = obj
            bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
            # Limpiar nombre si tiene .001 etc.
            if '.' in obj.name and not obj.name.startswith('class_'):
                obj.name = obj.name.split('.')[0]
    print("Preparación completada. Listo para exportar OBJ.")

# Ejemplo de uso (descomenta lo que necesites):
# rename_selected_for_entity("light")
# create_point_entity("info_player_start", (0, 0, 1))
# prepare_for_export()

print("o2d3m helper cargado. Usa las funciones desde la consola de Python.")
