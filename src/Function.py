# ------------------------------------------------------------------------------
# Course: Object-oriented Modelling and Programming in Engineering
# Title: Homework 1
# File: Function.py
# Description: Defines the physical power system, generates grid points, 
#              and handles visualization using the vedo library.
# ------------------------------------------------------------------------------

import numpy as np
from vedo import Line, Plotter, Rectangle

class Function:
    """
    Represents the oscillating energy system defined by the power equation P(t).
    
    Attributes:
        __MAT_NUMBER (int): My matriculation number.
        __A1 (float): Calculated coefficient based on matriculation number.
        __F1 (float): Frequency of the system in Hz.
        __T_MAX (int): Maximum time for simulation in seconds.
        __N (int): Number of grid points for discretization.
        __time_grid (np.array): Array of time points.
        __rectangles (list): List of vedo.Rectangle objects for visualization.
    """
   
    def __init__(self):
        """
        Initializes the system parameters and generates the initial time grid.
        """
        self.__MAT_NUMBER = 128598
        self.__A1 = self.__MAT_NUMBER / 40000 
        self.__F1 = 2.0
        self.__T_MAX = 20
        self.__N = 1000
        self.__time_grid = self.generate_time_grid()
        self.__rectangles = []
        
    def get_power(self, t=None):
        """
        Calculates the power P(t) according to the formula:
        P(t) = a1 * t + sin(2 * pi * f1 * t)

        Args:
            np.array: t is the Time points to evaluate as internal grid.

        Returns:
            np.array: The calculated power values based on t values
        """
        if (t is None):
            t = self.generate_time_grid()
        return self.__A1 * t + np.sin(2 * np.pi * self.__F1 * t)
   
    def generate_time_grid(self):
        """
        Generates equidistant time points from 0 to T_MAX.

        Returns:
            np.array: Array of N time points.
        """
        return np.linspace(0, self.__T_MAX, self.__N)

    def plot(self):
        """
        Plots the function curve and the integration rectangles using vedo.
        """
        t = self.generate_time_grid()
        p = self.get_power()
        
        # Create the line for the function P(t)
        line = Line(np.column_stack([t, p]), c="red")
        
        # Display the plot with the function line and rectangles
        
        plt = Plotter()
        
        # Customize axes with custom labels
        # Use a dictionary to define titles for x (t) and y (p)
        axes_customize = dict(
           xtitle="t [s]",  # Time in seconds
           ytitle="P(t) [W]",  # Power in Watts
           ztitle=""        # Leave Z empty since it's a 2D plot
           )
        
        # Display the plot with the function line and rectangles
        plt.show(line, self.__rectangles, axes=axes_customize)
        
    def visualize(self):
        """
        Generates the geometric rectangles for the visualization of the 
        numerical integration (Rectangle Method).
        """
        # Create a coarser grid for clear visualization (20 intervals)
        t = np.linspace(0, 20, 21)
        
        # Calculate midpoints for the rectangle height
        t_mid = (t[:-1] + t[1:]) / 2.0
        p_mid = self.get_power(t_mid)
        
        # Generate a rectangle object for each interval
        for i in range(len(t_mid)):
            p1 = (t[i], 0.0, 0.0)             # Bottom-left corner
            p2 = (t[i + 1], p_mid[i], 0.0)    # Top-right corner
            rect = Rectangle(p1=p1, p2=p2, c="blue")
            self.__rectangles.append(rect)