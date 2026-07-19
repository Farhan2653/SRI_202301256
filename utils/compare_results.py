import pandas as pd
import matplotlib.pyplot as plt
import os

# Create comparison folder
os.makedirs("comparison", exist_ok=True)

# Read CSV files
ppo = pd.read_csv("results/ppo_results.csv")
fixed = pd.read_csv("results/fixed_results.csv")

####################################################
# Summary Metrics
####################################################

summary = pd.DataFrame({
    "Metric": [
        "Average Queue",
        "Maximum Queue",
        "Average Waiting",
        "Maximum Waiting",
        "Average Vehicles"
    ],
    "PPO": [
        ppo["Queue"].mean(),
        ppo["Queue"].max(),
        ppo["Waiting"].mean(),
        ppo["Waiting"].max(),
        ppo["Vehicles"].mean()
    ],
    "Fixed-Time": [
        fixed["Queue"].mean(),
        fixed["Queue"].max(),
        fixed["Waiting"].mean(),
        fixed["Waiting"].max(),
        fixed["Vehicles"].mean()
    ]
})

print(summary)

summary.to_csv("comparison/summary.csv", index=False)

####################################################
# Queue Comparison
####################################################

plt.figure(figsize=(12,5))
plt.plot(ppo["Queue"], label="PPO")
plt.plot(fixed["Queue"], label="Fixed-Time")
plt.title("Queue Length Comparison")
plt.xlabel("Step")
plt.ylabel("Queue Length")
plt.legend()
plt.grid(True)
plt.savefig("comparison/queue_comparison.png")
plt.close()

####################################################
# Waiting Comparison
####################################################

plt.figure(figsize=(12,5))
plt.plot(ppo["Waiting"], label="PPO")
plt.plot(fixed["Waiting"], label="Fixed-Time")
plt.title("Waiting Time Comparison")
plt.xlabel("Step")
plt.ylabel("Waiting Time (s)")
plt.legend()
plt.grid(True)
plt.savefig("comparison/waiting_comparison.png")
plt.close()

####################################################
# Vehicles Comparison
####################################################

plt.figure(figsize=(12,5))
plt.plot(ppo["Vehicles"], label="PPO")
plt.plot(fixed["Vehicles"], label="Fixed-Time")
plt.title("Vehicles in Network")
plt.xlabel("Step")
plt.ylabel("Vehicles")
plt.legend()
plt.grid(True)
plt.savefig("comparison/vehicles_comparison.png")
plt.close()

print("\nComparison completed successfully!")
print("Results saved in comparison/")