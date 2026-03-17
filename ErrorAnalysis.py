# ------------------------------------------------------------------------------
# Course: Object-oriented Modelling and Programming in Engineering
# Title: Homework 1
# File: ErrorAnalysis.py
# Description: Compares numerical integration results with the analytical
#              solution to calculate absolute and relative errors.
# ------------------------------------------------------------------------------

import numpy as np

class ErrorAnalysis:
    """
    Calculates and reports errors for numerical integration methods.
    
    Attributes:
        __method_name (str): Name of the numerical method used.
        __numerical_result (float): The result from the numerical integration.
        __analytical_result (float): The exact analytical solution.
        __abs_error (float): Absolute error.
        __rel_error (float): Relative error in percent.
    """

    def __init__(self, method_name, numerical_result):
        """
        Initializes the error analysis for a specific method result.
        
        Args:
            method_name (str): Description of the method.
            numerical_result (float): The calculated integral value.
        """
        self.__method_name = method_name
        self.__numerical_result = numerical_result
        # Calculate the exact solution immediately upon initialization
        self.__analytical_result = self.__calculate_analytical_integral()
        self.__abs_error = 0.0
        self.__rel_error = 0.0

    def __calculate_analytical_integral(self):
        """
        Computes the exact definite integral of P(t) from 0 to 20 manually.
        
        Function: P(t) = a1*t + sin(2*pi*f1*t)
        Integral: [0.5*a1*t^2 - (1/(2*pi*f1))*cos(2*pi*f1*t)]
        
        Returns:
            float: The exact integral value.
        """
        # Constants based on the contstants provided in the Function class
        mat_number = 128598
        a1 = mat_number / 40000.0
        f1 = 2.0
        t_max = 20.0
        
        # Evaluate antiderivative at upper bound (t=20)
        upper = (0.5 * a1 * (t_max**2)) - (1 / (2 * np.pi * f1) * np.cos(2 * np.pi * f1 * t_max))
        
        # Evaluate antiderivative at lower bound (t=0)
        lower = (0.5 * a1 * (0**2)) - (1 / (2 * np.pi * f1) * np.cos(0))
        
        return upper - lower

    def calculate_absolute_error(self):
        """
        Computes absolute error: |Exact - Numerical|
        """
        self.__abs_error = abs(self.__analytical_result - self.__numerical_result)

    def calculate_relative_error(self):
        """
        Computes relative error: (|Exact - Numerical| / Exact) * 100
        """
        if self.__analytical_result != 0:
            self.__rel_error = (self.__abs_error / abs(self.__analytical_result)) * 100.0
        else:
            self.__rel_error = 0.0

    def report(self):
        """
        Prints a formatted report of the results and errors to the console.
        """
        print(f"--- {self.__method_name} ---")
        print(f"Analytical Result : {self.__analytical_result:.7f}")
        print(f"Numerical Result  : {self.__numerical_result:.7f}")
        print(f"Absolute Error    : {self.__abs_error:.7f}")
        print(f"Relative Error    : {self.__rel_error:.7f} %")
        print("-" * 30)