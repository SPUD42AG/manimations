from manim import *
import copy

class TransformFun(Scene):
    def construct(self):
        circle = Circle()# create a circle
        triangle = Triangle()  # create a square
        square = Square()
        
        shape = copy.deepcopy(triangle)

        self.play(Create(shape))
        self.play(shape.animate.rotate(PI))
        self.play(Transform(shape, circle))

        self.play(Transform(shape, triangle))
        self.play(shape.animate.rotate(PI))
        self.play(Transform(shape, circle))

        self.play(Transform(shape, square))  # 4. transform the circle into a square
        self.play(shape.animate.set_fill(GREEN, opacity = 0.5)) #5. fill in color

class GraphFun(Scene):
    def construct(self):
        vertices = [1, 2, 3, 4]
        edges = [(1, 2), (2, 3), (3, 4), (4, 1)]
        partitions = [[1, 2], [3, 4]]
        
        graph = Graph(vertices, edges, layout = "circular", labels = True, vertex_config = {"fill_color": BLUE}, edge_config = {"stroke_color": PURPLE})
        graph_1 = Graph(vertices, edges, layout = "spiral", labels = True, vertex_config = {"fill_color": GREEN}, edge_config = {"stroke_color": RED})
        graph_2 = Graph(vertices, edges, layout = "spring", labels = True, vertex_config = {"fill_color": RED}, edge_config = {"stroke_color": GREEN})
        graph_3 = Graph(vertices, edges, partitions = partitions, layout = "partite", labels = True, vertex_config = {"fill_color": PURPLE}, edge_config = {"stroke_color": BLUE})
        
        shape = copy.deepcopy(graph) 
        
        self.play(Create(shape))
        
        self.play(Transform(shape, graph_1))
        self.play(shape.animate.rotate(PI))
        
        self.play(Transform(shape, graph_2))
        self.play(shape.animate.rotate(PI))
        
        self.play(Transform(shape, graph_3))
        self.play(shape.animate.rotate(PI))
        
        self.play(Transform(shape, graph))
        self.play(shape.animate.rotate(PI))

class GraphExtraFun(Scene):
    def construct(self):
        
        polarplane = PolarPlane(azimuth_units = "PI radians", size = 6, azimuth_label_font_size = 33.6, radius_config = {"font_size": 33.6},).add_coordinates()
        
        self.add(polarplane)
        
class ComplexFun(Scene):
    def construct(self):
        
        plane = ComplexPlane().add_coordinates()
        
        self.add(plane)
        
        d1 = Dot(plane.n2p(2 + 1j), color=YELLOW)
        d2 = Dot(plane.n2p(-3 - 2j), color=YELLOW)
        
        label1 = MathTex("2+i").next_to(d1, UR, 0.1)
        label2 = MathTex("-3-2i").next_to(d2, UR, 0.1)
        
        self.add(d1, label1, d2, label2)
        