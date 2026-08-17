from GlobalConstant import GlobalConstant
from Function import Function
from Visualization import Visualization

class VisualizationTester:

    def __init__(self):
        self.a1 = GlobalConstant.A1_COEFF
        self.f1 = GlobalConstant.F1_FREQ
        self.t_max = GlobalConstant.T_MAX
        self.n_grids = GlobalConstant.N_GRIDS
        self.power_function = Function(
            a1_coeff=self.a1, 
            f1_freq=self.f1, 
            t_max=self.t_max, 
            N_grids=self.n_grids
        )
        self.plotter = Visualization(self.power_function)

    def run(self):
        self.plotter.plot_energy_area()