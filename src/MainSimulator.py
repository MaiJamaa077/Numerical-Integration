from Function import Function
from NumericalIntegration import NumericalIntegration
from EnergyAnalyzer import EnergyAnalyzer

A1_COEFF = 128598 / 40000 
F1_FREQ = 2.0             
T_MAX = 20.0              
N_GRIDS = 2000           

def run_simulation():
    power_function = Function(
        a1_coeff=A1_COEFF, 
        f1_freq=F1_FREQ, 
        t_max=T_MAX, 
        N_grids=N_GRIDS
    )
    
    integrator = NumericalIntegration(power_function)
    
    # RECTANGLE METHOD (Midpoint Sum)
    e_rect = integrator.rectangle_method()
    analyzer_rect = EnergyAnalyzer(
        method_name="Rectangle Method (Midpoint)", 
        numerical_value=e_rect
    )
    analyzer_rect.report()

    # TRAPEZOIDAL METHOD
    e_trap = integrator.trapezoidal_method()
    analyzer_trap = EnergyAnalyzer(
        method_name="Trapezoidal Method", 
        numerical_value=e_trap
    )
    analyzer_trap.report()
    
    # SIMPSON'S 1/3 METHOD
    if N_GRIDS % 2 == 0:
        e_simp = integrator.simpsons_method()
        analyzer_simp = EnergyAnalyzer(
            method_name="Simpson's 1/3 Method", 
            numerical_value=e_simp
        )
        analyzer_simp.report()
    else:
        print("\n The N_GRIDS value must be an even number.")

if __name__ == "__main__":
    run_simulation()