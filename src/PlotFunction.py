import numpy as np
from vedo import *


# Given Data:
__T_MAX = 20.0     # Upper limit of integration
__F1 = 2.0         # Frequency f1
__N = 200          # Minimum number of sub-intervals (10 points/sec * 20 sec)
__REG_NUM = 128598
__A1 = __REG_NUM / 40000
__E_ANALYTICAL_RESULT = 642.990


class PlotFunction:
    
    def __init__(self, function):       
        self.__function = function
        self.__LOWER_BOUND = 0
        self.__UPPER_BOUND = 20
        self.__GRID_NUMBER = 1000
        
        
    
    def calculate_coordinate(self, t):
        if t is None:
            t = np.linspace(self.__LOWER_BOUND, self.__UPPER_BOUND, self.__GRID_NUMBER)
        p = eval(self.__function)
        return t, p
    
    def plot(self):
        t, p = self.calculate_coordinate()
        
        line = Line(np.column_stack([t, p]), c="red")
        plotter = Plotter()
        plotter.show(line, axes=1).close()
        
        
func = "3.21495*t+np.sin(4*np.pi*t)"
p = PlotFunction(func)
p.plot()   