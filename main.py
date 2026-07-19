from env.traffic_env import TrafficSignalEnv
import random

env = TrafficSignalEnv("sumo/network/traffic.sumocfg")

state, info = env.reset()

for i in range(20):

    action = random.randint(0, 1)

    state, reward, terminated, truncated, info = env.step(action)

    print(f"Step {i}")
    print("Action :", action)
    print("State  :", state)
    print("Reward :", reward)
    print("----------------")

env.close()