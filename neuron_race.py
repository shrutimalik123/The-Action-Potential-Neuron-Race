import random
import time

def neuron_race_game():
    # 1. Biological Setup
    millivolts = -70  # Resting potential
    threshold = -55   # The "All-or-None" trigger
    peak = 40         # Maximum depolarization
    signal_position = 0
    goal = 5
    
    print("--- 🧠 THE ACTION POTENTIAL: NEURON RACE 🧠 ---")
    print("Mission: Send an electrical signal to the end of the axon!")
    print(f"Resting Potential: {millivolts}mV | Threshold: {threshold}mV")
    print("Rules: Pump Na+ to increase voltage. Reach the threshold to FIRE!")

    # 2. Game Loop
    while signal_position < goal:
        print(f"\nPosition: {'-' * signal_position}⚡{'-' * (goal-signal_position)}")
        print(f"Current Membrane Potential: {millivolts}mV")
        
        print("Choices:")
        print("N) Open Sodium (Na+) Channels (Voltage UP)")
        print("K) Open Potassium (K+) Channels (Voltage DOWN)")
        
        choice = input("\nAction: ").strip().upper()

        # 3. Depolarization Logic
        if choice == 'N':
            boost = random.randint(5, 10)
            millivolts += boost
            print(f"➕ Na+ ions rush in! Voltage rises by {boost}mV.")
            
            # Check for Action Potential Trigger
            if millivolts >= threshold:
                print("💥 THRESHOLD REACHED! The neuron fires an Action Potential!")
                time.sleep(1)
                print(f"📈 Voltage surges to {peak}mV!")
                millivolts = peak
                
                # Step 4: Repolarization Requirement
                print("\n⚠️ SYSTEM OVERLOAD: You must repolarize (K+) before moving forward.")
                while millivolts > -70:
                    k_choice = input("Press 'K' to flush Potassium (K+): ").strip().upper()
                    if k_choice == 'K':
                        drop = random.randint(20, 30)
                        millivolts -= drop
                        print(f"➖ K+ rushes out! Voltage drops to {max(millivolts, -70)}mV.")
                    else:
                        print("...The signal is stuck. You must reset the voltage!")
                
                signal_position += 1
                print("🏃 Signal advanced to the next Node of Ranvier!")
        
        # 4. Failed Trigger
        elif choice == 'K':
            millivolts = max(millivolts - 10, -70)
            print(f"➖ K+ channels opened. Potential dropped to {millivolts}mV.")
        else:
            print("❓ Unknown command.")

    # 5. End State
    print(f"\n--- 🏁 MISSION SUCCESS ---")
    print("The signal reached the Synapse! Neurotransmitters released.")

neuron_race_game()
