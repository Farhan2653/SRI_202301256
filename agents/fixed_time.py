import os
import sys
import pandas as pd
import traci

if "SUMO_HOME" in os.environ:
    tools = os.path.join(os.environ["SUMO_HOME"], "tools")
    sys.path.append(tools)
else:
    raise EnvironmentError("SUMO_HOME not found")

SUMO_BINARY = "sumo"

SUMO_CMD = [
    SUMO_BINARY,
    "-c",
    "sumo/network/traffic.sumocfg"
]

GREEN_TIME = 30      # seconds
YELLOW_TIME = 3      # seconds

TL_ID = "J5"

queue_history = []
waiting_history = []
vehicle_history = []

traci.start(SUMO_CMD)

phase = 0

while traci.simulation.getMinExpectedNumber() > 0:

    ####################################################
    # Green Phase
    ####################################################

    traci.trafficlight.setPhase(TL_ID, phase)

    for _ in range(GREEN_TIME):

        traci.simulationStep()

        queue = (
            traci.edge.getLastStepHaltingNumber("-E3")
            + traci.edge.getLastStepHaltingNumber("-E4")
            + traci.edge.getLastStepHaltingNumber("-E5")
            + traci.edge.getLastStepHaltingNumber("-E6")
        )

        waiting = 0
        for vehicle in traci.vehicle.getIDList():
            waiting += traci.vehicle.getWaitingTime(vehicle)

        vehicles = traci.vehicle.getIDCount()

        queue_history.append(queue)
        waiting_history.append(waiting)
        vehicle_history.append(vehicles)

    ####################################################
    # Yellow Phase
    ####################################################

    if phase == 0:
        traci.trafficlight.setPhase(TL_ID, 1)
    else:
        traci.trafficlight.setPhase(TL_ID, 3)

    for _ in range(YELLOW_TIME):
        traci.simulationStep()

    ####################################################
    # Switch Direction
    ####################################################

    phase = 2 if phase == 0 else 0

traci.close()

df = pd.DataFrame({
    "Queue": queue_history,
    "Waiting": waiting_history,
    "Vehicles": vehicle_history
})

df.to_csv("results/fixed_results.csv", index=False)

print("Fixed-Time simulation completed.")