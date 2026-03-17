# ------------------------------------------------------------------------------
# Course: Object-oriented Modelling and Programming in Engineering
# Title: Homework 1
# File: EnergySimulation.py
# Description: Main execution script. Coordinates the Function setup, 
#              Numerical Integration, and Error Analysis reporting.
# ------------------------------------------------------------------------------

from Function import Function
from NumericalIntegration import NumericalIntegration
from ErrorAnalysis import ErrorAnalysis

class EnergySimulation:
    """
    Main container class for running the energy simulation tasks.
    Execution begins immediately upon class definition.
    """

    # --- 1. SETUP ---
    function = Function()
    numerical_integration = NumericalIntegration(function)
    
    # --- 2. CALCULATION ---
    print("\n Numerical Integration Calculations")
    
    # Run integration methods
    rectangle_method = numerical_integration.rectangle_method()
    trapezoidal_method = numerical_integration.trapezoidal_method()
    simpsons_method = numerical_integration.simpsons_method()
    print()
    
    # --- 3. ERROR ANALYSIS & REPORTING ---
    print("Error Analysis and Reporting")
    
    # Rectangle Method Analysis
    error_analysis_rect = ErrorAnalysis("Rectangle Method (Midpoint Rule)", rectangle_method)
    error_analysis_rect.calculate_absolute_error()
    error_analysis_rect.calculate_relative_error()
    error_analysis_rect.report()
    
    # Trapezoidal Method Analysis
    error_analysis_trap = ErrorAnalysis("Trapezoidal Method", trapezoidal_method)
    error_analysis_trap.calculate_absolute_error()
    error_analysis_trap.calculate_relative_error()
    error_analysis_trap.report()
    
    # Simpson's 1/3 Method Analysis
    if simpsons_method != 0.0:
        error_analysis_simp = ErrorAnalysis("Simpson's 1/3 Method", simpsons_method)
        error_analysis_simp.calculate_absolute_error()
        error_analysis_simp.calculate_relative_error()
        error_analysis_simp.report()