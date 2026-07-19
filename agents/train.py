import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(PROJECT_ROOT)

from stable_baselines3 import PPO
from stable_baselines3.common.monitor import Monitor

from env.traffic_env import TrafficSignalEnv


env = TrafficSignalEnv(
    "sumo/network/traffic.sumocfg"
)

env = Monitor(env)

model = PPO(
    "MlpPolicy",
    env,
    verbose=1,
    learning_rate=3e-4,
    gamma=0.99,
    n_steps=256,
    batch_size=64,
    tensorboard_log="./logs/"
)

model.learn(total_timesteps=100000)

model.save("models/ppo_traffic")

env.close()