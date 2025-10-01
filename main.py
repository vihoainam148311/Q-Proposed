import numpy as np
#import multiprocessing
from src.simulation.simulator import Simulator
from src.utilities.policies import *


def main():
    """ the place where to run simulations and experiments. """

    drones = range(20,30,15)

    '''
    sim = Simulator(5, 1)
    sim.run()
    sim.close()
    '''
    #grid_search(drones, alphas, gammas, divs, epsilons, Epsilon(), negRewards)
    seed_results = []


    for drone in drones:
        values = []
        times = []
        for seed in range(1, 3):
            sim = Simulator(drone, seed)
            sim.run()
            sim.close()
            sim.metrics.other_metrics()
            First_metric = sim.metrics.packet_mean_delivery_time
            seed_results.append((drone, seed, First_metric))
    np.save("Seed_Results.npy", np.array(seed_results))


if __name__ == "__main__":
    main()
