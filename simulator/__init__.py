from .habitat_simulator import HabitatSimulator
from .hm3d_simulator import HM3DSimulator


# def get_simulator(cfg):
#     return HabitatSimulator(cfg.simulator, cfg.scene)

def get_simulator(cfg):
    return HM3DSimulator(cfg.simulator, cfg.scene)