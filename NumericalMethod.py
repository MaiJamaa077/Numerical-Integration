from PlotFunction import PlotFunction
import numpy as np

class NumericalMethod:
    def __init__(self, funtion_plotter):
        self.__func_plt = funtion_plotter
        
        
    def triange_method(self):
        t, p = self.__func_plt.calculate_coordinate()
        t_mid = (t[:-1] + t[1:])/2
        p_mid = self.__func_plt.calculate_coordinate(t_mid)
        dt = abs(t[0] - t[1])
        
        return np.sum(p_mid * dt)