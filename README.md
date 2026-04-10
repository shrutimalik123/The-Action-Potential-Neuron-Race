# 🧠 The Action Potential: Neuron Race - Electrophysiology Sim

A biological strategy game that puts you in control of an axonal membrane. To send a signal from the brain to the muscles, you must manage the delicate balance of Ion Channels. Use Sodium ($Na^+$) to depolarize the cell and reach the firing threshold, then use Potassium ($K^+$) to reset the system for the next "jump." This game demonstrates the fundamental mechanics of the human nervous system.

This project focuses on teaching:
* **The All-or-None Principle:** Implementing a logic gate that only triggers a major event (the Action Potential) if a specific numeric threshold ($-55mV$) is met.
* **State Resetting (Refractory Period):** Forcing a "Repolarization" phase where the player must return a variable to its resting state before further progress is allowed.
* **Randomized Fluctuations:** Using `random.randint` to simulate the variable flow of ions through protein channels.
* **Saltatory Conduction Logic:** Representing the physical movement of a signal across a distance (Nodes of Ranvier) using a position-based counter.

---

## ✨ Features

* **Real-Time Voltage Tracking:** Displays the membrane potential in millivolts ($mV$), shifting between resting ($-70mV$), threshold ($-55mV$), and peak ($+40mV$).
* **Biologically Accurate Mechanics:** Includes the two-step process of $Na^+$ influx (Depolarization) followed by $K^+$ efflux (Repolarization).
* **Visual Progress Bar:** A dynamic terminal-based axon map showing the electrical impulse traveling toward the synapse.
* **Interactive Firing Loop:** A specialized "Sub-Loop" that takes over once the threshold is reached, simulating the mandatory reset period of a neuron.

---

## 🚀 How to Run the Game

### 1. Prerequisites
You need **Python 3** installed.

### 2. Setup and Execution
1.  **Save the Code:** Save the script as `neuron_race.py`.
2.  **Open Terminal:** Navigate to the folder containing the file.
3.  **Run the Script:**
    ```bash
    python neuron_race.py
    ```

### 3. Gameplay Instructions
1.  **Pump Sodium (N):** Increase the voltage. You must reach **-55mV** to fire. If you fail to hit the threshold, the signal will not advance.
2.  **Fire!:** Once the threshold is hit, the voltage will surge to **+40mV**. 
3.  **Repolarize (K):** You cannot move again until you pump Potassium out to bring the voltage back down to **-70mV**. 
4.  **Reach the Synapse:** Advance the signal 5 times to successfully release neurotransmitters and complete the race.



---

## 🧠 Code Structure Highlights

### The All-or-None Trigger
This `if` statement represents the most important rule in neurobiology. Unless the voltage is $\ge -55mV$, the `signal_position` cannot increase.

```python
if millivolts >= threshold:
    print("💥 THRESHOLD REACHED!")
    # Proceed to fire and advance signal

