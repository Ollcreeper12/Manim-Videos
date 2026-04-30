from manim import *
import numpy as np

text_loc = (-4.5, 3.5, 0)

class lin(Scene):
    def construct(self):
        lin = Text("Linear").move_to(text_loc)
        axis = Axes(x_range=[0, 1.1, 0.1], y_range=[0, 1.1, 0.1], x_length = 6, y_length = 6, axis_config={"include_numbers": True})

        self.play(Write(axis), Write(lin))

        self.wait()

        plot = axis.plot(lambda x: x).set_color(RED)

        self.play(Write(plot, rate_func=smooth))

        self.wait(3)

class cube_in(Scene):
    def construct(self):
        lin = Text("Cubic Ease In").move_to(text_loc)
        axis = Axes(x_range=[0, 1.1, 0.1], y_range=[0, 1.1, 0.1], x_length = 6, y_length = 6, axis_config={"include_numbers": True})

        self.play(Write(axis), Write(lin))

        self.wait()

        plot = axis.plot(lambda x: np.pow(x, 3)).set_color(BLUE)

        self.play(Write(plot, rate_func=smooth))

        self.wait(3)

class cube_out(Scene):
    def construct(self):
        lin = Text("Cubic Ease Out").move_to(text_loc)
        axis = Axes(x_range=[0, 1.1, 0.1], y_range=[0, 1.1, 0.1], x_length = 6, y_length = 6, axis_config={"include_numbers": True})

        self.play(Write(axis), Write(lin))

        self.wait()

        plot = axis.plot(lambda x: 1 - np.pow((1 - x), 3)).set_color(GREEN)

        self.play(Write(plot, rate_func=smooth))

        self.wait(3)


class all(Scene):
    def construct(self):
        lin = Text("Linear, Cubic Ease In, And Cubic Ease Out").move_to((-0.5, 3.5, 0))
        axis = Axes(x_range=[0, 1.1, 0.1], y_range=[0, 1.1, 0.1], x_length = 6, y_length = 6, axis_config={"include_numbers": True})
        lin.z_index = 10

        self.play(Write(axis), Write(lin))

        self.wait()

        plot = axis.plot(lambda x: x).set_color(RED)
        plot1 = axis.plot(lambda x: np.pow(x, 3)).set_color(BLUE)
        plot2 = axis.plot(lambda x: 1 - np.pow((1 - x), 3)).set_color(GREEN)

        self.play(
            Write(plot, rate_func=smooth),
            Write(plot1, rate_func=smooth),
            Write(plot2, rate_func=smooth)
        )

        self.wait(3)