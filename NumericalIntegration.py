# ------------------------------------------------------------------------------
# Course: Object-oriented Modelling and Programming in Engineering
# Title: Homework 1
# File: NumericalIntegration.py
# Description: Implements numerical integration algorithms: Rectangle, 
#              Trapezoidal, and Simpson's Rule.
# ------------------------------------------------------------------------------

import numpy as np


class NumericalIntegration:
    """
    Performs numerical integration on a Function object.

    Attributes:
        __function (Function): The function object to be integrated.
        __t_points (np.array): Time grid points.
        __p_values (np.array): Power values at the grid points.
        __dt (float): Step size between grid points.
    """

    def __init__(self, function):
        """
        Constructor initializes the grid and calculates step size (dt).
        
        Args:
            function (Function): The physics model to integrate.
        """
        self.__function = function
        self.__t_points = function.generate_time_grid()
        self.__p_values = function.get_power()
        self.__dt = abs(self.__t_points[0] - self.__t_points[1])

       
    # 1. RECTANGLE METHOD (Midpoint Sum)
    def rectangle_method(self): 
        """
        Calculates the integral using the Rectangle Method (Midpoint Rule).
        
        Returns:
            float: The calculated integral.
        """
        # Calculate midpoints between existing grid points
        t_midpoints = (self.__t_points[:-1] + self.__t_points[1:]) / 2.0
        p_midpoints = self.__function.get_power(t_midpoints)
        
        # Sum of areas (height * width)
        result = np.sum(p_midpoints * self.__dt)
        return result


    # 2. TRAPEZOIDAL METHOD
    def trapezoidal_method(self):
        """
        Calculates the integral using the Trapezoidal Rule.
        
        Returns:
            float: The calculated integral.
        """
        # Sum the interior points
        sum_interior = np.sum(self.__p_values[1:-1])
        # Apply formula: h/2 * (y0 + 2*sum + yn)
        result = (self.__dt / 2.0) * (self.__p_values[0] + 2 * sum_interior + self.__p_values[-1])
        return result


    # 3. SIMPSON'S 1/3 METHOD
    def simpsons_method(self):
        """
        Calculates the integral using Simpson's 1/3 Rule.
        
        Returns:
            float: The calculated integral, or 0.0 if grid size is invalid.
        """
        # Check if the number of points allows for Simpson's rule application
        if len(self.__p_values) % 2 != 0:
            print("Please enter an even number as N value.")
            return 0.0 

        # Separate odd and even indices for the formula
        sum_odd = np.sum(self.__p_values[1:-1:2])   
        sum_even = np.sum(self.__p_values[2:-1:2])   
        
        # Apply formula: h/3 * (y0 + 4*odd + 2*even + yn)
        result = (self.__dt / 3.0) * (self.__p_values[0] + 4 * sum_odd + 2 * sum_even + self.__p_values[-1])
        return result