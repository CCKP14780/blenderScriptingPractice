import bpy

bpy.ops.mesh.primitive_cube_add(size=4)

for i in range(10):
    for j in range(10):
        cube_obj = bpy.context.active_object
        loc = cube_obj.location
        cube_obj.location = (i,0,j)