import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(PROJECT_ROOT)

from stable_baselines3 import PPO
from env.traffic_env import TrafficSignalEnv

env = TrafficSignalEnv("sumo/network/traffic.sumocfg")

# Use GUI for visualization
env.sumoBinary = "sumo-gui"
env.sumoCmd = [
    env.sumoBinary,
    "-c",
    env.config_file
]

model = PPO.load("models/ppo_traffic")

obs, info = env.reset()

while True:
    action, _ = model.predict(obs, deterministic=True)

    obs, reward, terminated, truncated, info = env.step(action)

    if terminated or truncated:
        break
import pandas as pd

df = pd.DataFrame({
    "Queue": env.queue_history,
    "Waiting": env.wait_history,
    "Reward": env.reward_history,
    "Vehicles": env.vehicle_history
})

df.to_csv("results/ppo_results.csv", index=False)
env.close()