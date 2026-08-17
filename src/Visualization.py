from vedo import Plotter, Line, Mesh
import numpy as np
from GlobalConstant import GlobalConstant

class Visualization:
    def __init__(self, power_function):
      
        self.__x = np.array(power_function.get_time_grid())
        self.__y = np.array(power_function.get_function_values())
        self.__t_max = power_function.get_T_max()
        self.__energy = GlobalConstant.ANALYTICAL_ENERGY_VALUE

    def plot_energy_area(self):
       
        points = np.column_stack((self.__x, self.__y))
        curve = Line(points, c='blue', lw=3)

        poly_pts = np.vstack([points, [self.__t_max, 0], [0, 0]])
        area = Mesh([poly_pts, [range(len(poly_pts))]]).c('cyan').alpha(0.3)

        avg = self.__energy / self.__t_max
        avg_line = Line([(0, avg), (self.__t_max, avg)], c='red', lw=2)

        plot = Plotter(bg='white', title="Energy Visualization")
        plot.show(curve, area, avg_line, axes=dict(xtitle='Time', ytitle='Power'))
        plot.close()