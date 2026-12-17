import bpy

class Patterns():
    def __init__(self, pattern_type = 0, n=2):
        self.pattern_type = pattern_type
        self.n = n

    def create_square(self):
        for i in range(10):
            for j in range(10):
                bpy.ops.mesh.primitive_cube_add(size=self.n)
                cube_obj = bpy.context.active_object
                loc = cube_obj.location
                cube_obj.location = (i*self.n,0,j*self.n)

    def create_triangle(self):
            for i in range(10):
                for j in range(i+1):
                    bpy.ops.mesh.primitive_cube_add(size=self.n)
                    cube_obj = bpy.context.active_object
                    loc = cube_obj.location
                    cube_obj.location = (i*self.n,0,j*self.n)

    def create_pattern(self):
        if self.pattern_type == 0:
            self.create_square()
        elif self.pattern_type == 1:
            self.create_triangle()


pat = Patterns(pattern_type=1, n=2)
pat.create_pattern()