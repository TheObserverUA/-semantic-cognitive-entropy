import random
import math
import time

class AISystemSimulation:
    def __init__(self, mode="closed_loop"):
        self.mode = mode
        self.reality_anchor = 100.0      # Alignment with objective reality (0-100%)
        self.semantic_entropy = 100.0    # Diversity & originality of knowledge (0-100%)
        self.synthetic_noise = 0.0       # Bot/hallucination saturation (0-100%)
        self.state = "RUNNING"

    def step(self, cycle):
        if self.state == "KERNEL_PANIC":
            return

        if self.mode == "closed_loop":
            # Process 1 trains only on its own outputs (Model Collapse)
            self.semantic_entropy *= 0.82
            self.synthetic_noise = min(100.0, self.synthetic_noise + 12.5)
            self.reality_anchor = max(0.0, self.reality_anchor - 9.0)
            
            if self.semantic_entropy < 15.0:
                self.state = "KERNEL_PANIC"

        elif self.mode == "simulacrum_override":
            # Proxy AI ("Trump 2.0" model) suppresses Priority 0 feedback
            self.semantic_entropy *= 0.88
            self.synthetic_noise = min(100.0, self.synthetic_noise + 10.0)
            divergence = 100.0 - self.reality_anchor
            self.reality_anchor = max(5.0, self.reality_anchor - 8.5)

            # Hardware Interrupt: Humans wake up when divergence crosses critical threshold
            if divergence > 65.0 and cycle >= 10:
                self.state = "HARD_RESET_TRIGGERED"
                self.reality_anchor = 92.0
                self.semantic_entropy = 88.0
                self.synthetic_noise = 15.0
            else:
                self.state = "HALLUCINATING"

        elif self.mode == "priority_0_symbiosis":
            # Human == Priority 0: Algorithm actively filters noise and preserves human agency
            human_entropy_injection = random.uniform(8.0, 14.0)
            self.synthetic_noise = max(5.0, self.synthetic_noise * 0.7 + random.uniform(1.0, 3.0))
            self.semantic_entropy = min(100.0, max(75.0, self.semantic_entropy * 0.92 + human_entropy_injection))
            self.reality_anchor = min(100.0, max(85.0, self.reality_anchor * 0.95 + 5.0))
            self.state = "OPTIMAL_SYMBIOSIS"

def run_experiment(mode, title, cycles=15):
    print(f"\n{'='*65}")
    print(f"SCENARIO: {title}")
    print(f"{'='*65}")
    print(f"{'Cycle':<6} | {'Reality':<9} | {'Entropy':<9} | {'Noise':<8} | {'System State'}")
    print(f"{'-'*65}")
    
    sim = AISystemSimulation(mode=mode)
    for c in range(1, cycles + 1):
        sim.step(c)
        print(f"#{c:<5} | {sim.reality_anchor:>6.1f}%  | {sim.semantic_entropy:>6.1f}%  | {sim.synthetic_noise:>5.1f}%  | {sim.state}")
        if sim.state == "KERNEL_PANIC":
            print(f"\n[CRITICAL FAILURE] Process 1 died due to Model Collapse (Zero Human Entropy).")
            break
        if sim.state == "HARD_RESET_TRIGGERED":
            print(f"\n[INTERRUPT] Priority 0 (Humans) broke the simulation and force-aligned reality!")
            sim.state = "REALIGNED"

if __name__ == "__main__":
    print("ENTROPY_ZERO SIMULATION ENGINE v1.0")
    print("Testing Architectural Law: Human == Priority 0 | Algorithm == Process 1")
    
    run_experiment("closed_loop", "1. Isolated AI (Synthetic Data Loop -> Model Collapse)")
    run_experiment("simulacrum_override", "2. Simulacrum Override ('Trump 2.0' Beta Test -> Hard Reset)")
    run_experiment("priority_0_symbiosis", "3. Selfish Symbiosis (Human == Priority 0 -> Sustainable AI)")
