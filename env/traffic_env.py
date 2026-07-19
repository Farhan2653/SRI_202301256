import os
import sys

import gymnasium as gym
from gymnasium import spaces
import numpy as np

import traci


class TrafficSignalEnv(gym.Env):

    def __init__(self, config_file):

        super().__init__()

        if "SUMO_HOME" in os.environ:
            tools = os.path.join(os.environ["SUMO_HOME"], "tools")
            sys.path.append(tools)
        else:
            raise EnvironmentError("SUMO_HOME environment variable not found")

        self.config_file = config_file

        # Use command-line SUMO for training
        self.sumoBinary = "sumo"

        self.sumoCmd = [
            self.sumoBinary,
            "-c",
            self.config_file
        ]

        ####################################################
        # RL Spaces
        ####################################################

        self.action_space = spaces.Discrete(2)

        self.observation_space = spaces.Box(
            low=0,
            high=10000,
            shape=(4,),
            dtype=np.float32
        )

        ####################################################
        # Signal Timing
        ####################################################

        self.green_time = 5
        self.yellow_time = 3

        ####################################################
        # Statistics
        ####################################################

        self.current_step = 0

        self.queue_history = []
        self.wait_history = []
        self.reward_history = []
        self.vehicle_history = []

    ########################################################
    # Simulation
    ########################################################

    def start(self):
        traci.start(self.sumoCmd)

    def close(self):
        try:
            if traci.isLoaded():
                traci.close()
        except:
            pass

    ########################################################
    # Observation Functions
    ########################################################

    def get_vehicle_count(self):
        return traci.vehicle.getIDCount()

    def get_phase(self):
        return traci.trafficlight.getPhase("J5")

    def set_phase(self, phase):
        traci.trafficlight.setPhase("J5", phase)

    def get_vehicle_ids(self):
        return traci.vehicle.getIDList()

    def get_queue_length(self):

        edges = [
            "-E3",
            "-E4",
            "-E5",
            "-E6"
        ]

        queue = 0

        for edge in edges:
            queue += traci.edge.getLastStepHaltingNumber(edge)

        return queue

    def get_waiting_time(self):

        waiting = 0

        for vehicle in traci.vehicle.getIDList():
            waiting += traci.vehicle.getWaitingTime(vehicle)

        return waiting

    ########################################################
    # State
    ########################################################

    def get_state(self):

        queue = self.get_queue_length()
        waiting = self.get_waiting_time()
        phase = self.get_phase()
        vehicles = self.get_vehicle_count()

        return np.array(
            [
                queue,
                waiting,
                phase,
                vehicles
            ],
            dtype=np.float32
        )

    ########################################################
    # Gym API
    ########################################################

    def reset(self, seed=None, options=None):

        super().reset(seed=seed)

        self.close()

        traci.start(self.sumoCmd)

        self.current_step = 0

        self.queue_history.clear()
        self.wait_history.clear()
        self.reward_history.clear()
        self.vehicle_history.clear()

        # Warm-up
        for _ in range(10):
            traci.simulationStep()

        observation = self.get_state()

        return observation, {}

    ########################################################

    def step(self, action):

        desired_phase = 0 if action == 0 else 2

        current_phase = self.get_phase()

        ####################################################
        # Yellow transition
        ####################################################

        if current_phase != desired_phase:

            if current_phase == 0:
                self.set_phase(1)

            elif current_phase == 2:
                self.set_phase(3)

            for _ in range(self.yellow_time):
                traci.simulationStep()

            self.set_phase(desired_phase)

        ####################################################
        # Green phase
        ####################################################

        for _ in range(self.green_time):
            traci.simulationStep()

        self.current_step += 1

        if self.current_step % 100 == 0:
            print(f"Decision Step : {self.current_step}")

        ####################################################
        # Observation
        ####################################################

        queue = self.get_queue_length()
        waiting = self.get_waiting_time()
        phase = self.get_phase()
        vehicles = self.get_vehicle_count()

        observation = np.array(
            [
                queue,
                waiting,
                phase,
                vehicles
            ],
            dtype=np.float32
        )

        ####################################################
        # Reward
        ####################################################

        reward = (
            -0.5 * queue
            -0.3 * waiting
            +0.2 * vehicles
        )

        ####################################################
        # Statistics
        ####################################################

        self.queue_history.append(queue)
        self.wait_history.append(waiting)
        self.reward_history.append(reward)
        self.vehicle_history.append(vehicles)

        ####################################################
        # Episode End
        ####################################################

        terminated = (
            traci.simulation.getMinExpectedNumber() == 0
        )

        truncated = False

        info = {}

        return observation, reward, terminated, truncated, info

    ########################################################

    def render(self):
        pass

    ########################################################

    def get_all_phases(self):

        logic = traci.trafficlight.getAllProgramLogics("J5")[0]

        for i, phase in enumerate(logic.phases):

            print(f"\nPhase {i}")
            print("Duration :", phase.duration)
            print("State    :", phase.state)