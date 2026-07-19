import pandas as pd
import matplotlib.pyplot as plt
import os

# Create output directory if it doesn't exist
os.makedirs("results", exist_ok=True)

# Load results
df = pd.read_csv("results/ppo_results.csv")

# ----------------------------
# Queue Length
# ----------------------------
plt.figure(figsize=(10, 5))
plt.plot(df["Queue"], linewidth=2)
plt.title("Queue Length During PPO Control")
plt.xlabel("Decision Step")
plt.ylabel("Queue Length (Vehicles)")
plt.grid(True)
plt.tight_layout()
plt.savefig("results/queue.png")
plt.close()

# ----------------------------
# Waiting Time
# ----------------------------
plt.figure(figsize=(10, 5))
plt.plot(df["Waiting"], linewidth=2)
plt.title("Vehicle Waiting Time During PPO Control")
plt.xlabel("Decision Step")
plt.ylabel("Waiting Time (Seconds)")
plt.grid(True)
plt.tight_layout()
plt.savefig("results/waiting.png")
plt.close()

# ----------------------------
# Reward
# ----------------------------
plt.figure(figsize=(10, 5))
plt.plot(df["Reward"], linewidth=2)
plt.title("Reward During PPO Training")
plt.xlabel("Decision Step")
plt.ylabel("Reward")
plt.grid(True)
plt.tight_layout()
plt.savefig("results/reward.png")
plt.close()

# ----------------------------
# Vehicles
# ----------------------------
plt.figure(figsize=(10, 5))
plt.plot(df["Vehicles"], linewidth=2)
plt.title("Vehicles in Network")
plt.xlabel("Decision Step")
plt.ylabel("Number of Vehicles")
plt.grid(True)
plt.tight_layout()
plt.savefig("results/vehicles.png")
plt.close()

print("Graphs saved successfully in the results folder!")