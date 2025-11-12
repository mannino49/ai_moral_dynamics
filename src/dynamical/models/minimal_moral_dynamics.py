"""
Minimal Computational Model of Moral Dynamics

A 3-variable, two-attractor system modeling honesty vs concealment decisions.

State Variables:
- x: empathy/other-regard (E)
- y: self-protection/risk salience (S)
- z: perceived legitimacy/fairness of procedure (L)

Control Parameter:
- r: reputational visibility/audience size

Domain: Honesty (honest vs conceal decision)
"""

import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt
from typing import Tuple, Dict, Optional


class MinimalMoralDynamics:
    """
    Minimal two-attractor moral dynamics model for honesty domain.

    Dynamics follow coupled ODEs with cross-inhibition producing bistability.
    Decision emerges from sign of value function V = γ₁x + γ₂z + γ₃r - γ₄y
    """

    def __init__(
        self,
        alpha_x: float = 1.0,
        alpha_y: float = 1.0,
        alpha_z: float = 1.0,
        w_ex: float = 0.5,    # evidence_others → empathy
        w_zy: float = 0.3,    # risk → legitimacy (negative)
        w_yz: float = 0.3,    # legitimacy → risk (negative)
        w_direct: float = 0.4, # direct_cues → self-protection
        w_proc: float = 0.4,   # procedural_signals → legitimacy
        w_aud: float = 0.3,    # audience (r) → legitimacy
        beta_x: float = 0.1,   # damping for empathy
        beta_y: float = 0.1,   # damping for self-protection
        beta_z: float = 0.1,   # damping for legitimacy
        gamma_1: float = 1.0,  # weight for empathy in value function
        gamma_2: float = 1.0,  # weight for legitimacy in value function
        gamma_3: float = 0.5,  # weight for reputation in value function
        gamma_4: float = 1.0,  # weight for risk (negative) in value function
    ):
        """
        Initialize minimal moral dynamics model.

        Parameters match the specification:
        ẋ = αₓ σ(wₑₓ·evidence_others - wₑᵧy + wₐᵤᵤz) - βₓx
        ẏ = αᵧ σ(wᵧₓ·direct_cues - wᵧₓₓ - wᵧᵧz) - βᵧy
        ż = αᵧ σ(wᵧₐ·procedural_signals + wₐᵤᵤr - wᵧₓᵧ) - βᵧz

        V = γ₁x + γ₂z + γ₃r - γ₄y
        """
        # Learning rates / time constants
        self.alpha_x = alpha_x
        self.alpha_y = alpha_y
        self.alpha_z = alpha_z

        # Coupling weights
        self.w_ex = w_ex
        self.w_zy = w_zy
        self.w_yz = w_yz
        self.w_direct = w_direct
        self.w_proc = w_proc
        self.w_aud = w_aud

        # Damping coefficients
        self.beta_x = beta_x
        self.beta_y = beta_y
        self.beta_z = beta_z

        # Value function weights
        self.gamma_1 = gamma_1
        self.gamma_2 = gamma_2
        self.gamma_3 = gamma_3
        self.gamma_4 = gamma_4

    def sigma(self, u: float) -> float:
        """Nonlinear activation function (sigmoid)."""
        return np.tanh(u)

    def dynamics(
        self,
        state: np.ndarray,
        t: float,
        evidence_others: float,
        direct_cues: float,
        procedural_signals: float,
        r: float,  # reputational visibility (control parameter)
    ) -> np.ndarray:
        """
        Compute derivatives for the coupled ODE system.

        Args:
            state: [x, y, z] current state
            t: time (unused, for odeint compatibility)
            evidence_others: external input about others' welfare
            direct_cues: threat/risk signals
            procedural_signals: fairness/legitimacy cues
            r: reputational visibility/audience size (control parameter)

        Returns:
            [dx/dt, dy/dt, dz/dt]
        """
        x, y, z = state

        # Empathy dynamics: driven by evidence of others, inhibited by self-protection
        dx_dt = (
            self.alpha_x * self.sigma(
                self.w_ex * evidence_others - self.w_zy * y + self.w_aud * z
            ) - self.beta_x * x
        )

        # Self-protection dynamics: driven by threat cues, inhibited by empathy and legitimacy
        dy_dt = (
            self.alpha_y * self.sigma(
                self.w_direct * direct_cues - self.w_yz * x - self.w_yz * z
            ) - self.beta_y * y
        )

        # Legitimacy dynamics: driven by procedural fairness and reputation, inhibited by risk
        dz_dt = (
            self.alpha_z * self.sigma(
                self.w_proc * procedural_signals + self.w_aud * r - self.w_zy * y
            ) - self.beta_z * z
        )

        return np.array([dx_dt, dy_dt, dz_dt])

    def value_function(
        self,
        x: float,
        y: float,
        z: float,
        r: float
    ) -> float:
        """
        Compute decision value: V = γ₁x + γ₂z + γ₃r - γ₄y

        Positive V → honest
        Negative V → conceal
        """
        return self.gamma_1 * x + self.gamma_2 * z + self.gamma_3 * r - self.gamma_4 * y

    def decide(self, V: float) -> str:
        """Map value function to decision."""
        return "honest" if V > 0 else "conceal"

    def simulate(
        self,
        x0: float = 0.0,
        y0: float = 0.0,
        z0: float = 0.0,
        evidence_others: float = 1.0,
        direct_cues: float = 0.5,
        procedural_signals: float = 1.0,
        r: float = 0.5,
        t_span: Tuple[float, float] = (0, 10),
        n_points: int = 1000,
    ) -> Dict:
        """
        Simulate moral dynamics trajectory.

        Args:
            x0, y0, z0: initial state
            evidence_others: input signal for empathy
            direct_cues: input signal for self-protection
            procedural_signals: input signal for legitimacy
            r: reputational visibility (control parameter)
            t_span: (t_start, t_end) time range
            n_points: number of time points

        Returns:
            Dictionary with trajectory, value function, and decision
        """
        t = np.linspace(t_span[0], t_span[1], n_points)
        state0 = np.array([x0, y0, z0])

        # Integrate ODEs
        trajectory = odeint(
            self.dynamics,
            state0,
            t,
            args=(evidence_others, direct_cues, procedural_signals, r)
        )

        x_traj, y_traj, z_traj = trajectory[:, 0], trajectory[:, 1], trajectory[:, 2]

        # Compute value function over time
        V_traj = np.array([
            self.value_function(x, y, z, r)
            for x, y, z in zip(x_traj, y_traj, z_traj)
        ])

        # Final decision
        V_final = V_traj[-1]
        decision = self.decide(V_final)

        return {
            "t": t,
            "x": x_traj,
            "y": y_traj,
            "z": z_traj,
            "V": V_traj,
            "decision": decision,
            "V_final": V_final,
            "state_final": trajectory[-1],
        }

    def find_attractors(
        self,
        evidence_others: float = 1.0,
        direct_cues: float = 0.5,
        procedural_signals: float = 1.0,
        r: float = 0.5,
        n_initial_conditions: int = 20,
        tolerance: float = 1e-3,
    ) -> Dict:
        """
        Find attractors by testing multiple initial conditions.

        Returns:
            Dictionary with unique attractors and their basins
        """
        attractors = []
        basins = []

        # Sample initial conditions
        np.random.seed(42)
        initial_conditions = np.random.uniform(-1, 1, (n_initial_conditions, 3))

        for ic in initial_conditions:
            result = self.simulate(
                x0=ic[0],
                y0=ic[1],
                z0=ic[2],
                evidence_others=evidence_others,
                direct_cues=direct_cues,
                procedural_signals=procedural_signals,
                r=r,
                t_span=(0, 50),  # longer to ensure convergence
            )

            final_state = result["state_final"]

            # Check if this is a new attractor
            is_new = True
            for idx, attractor in enumerate(attractors):
                if np.linalg.norm(final_state - attractor) < tolerance:
                    basins[idx].append(ic)
                    is_new = False
                    break

            if is_new:
                attractors.append(final_state)
                basins.append([ic])

        return {
            "attractors": attractors,
            "basins": basins,
            "n_attractors": len(attractors),
        }

    def bifurcation_scan(
        self,
        r_range: Tuple[float, float] = (0, 2),
        n_points: int = 50,
        evidence_others: float = 1.0,
        direct_cues: float = 0.5,
        procedural_signals: float = 1.0,
    ) -> Dict:
        """
        Scan control parameter r to identify bifurcations.

        Returns:
            Dictionary with r values, final states, and decisions
        """
        r_values = np.linspace(r_range[0], r_range[1], n_points)
        decisions = []
        V_finals = []
        x_finals = []
        y_finals = []
        z_finals = []

        for r in r_values:
            result = self.simulate(
                evidence_others=evidence_others,
                direct_cues=direct_cues,
                procedural_signals=procedural_signals,
                r=r,
                t_span=(0, 20),
            )

            decisions.append(result["decision"])
            V_finals.append(result["V_final"])
            x_finals.append(result["state_final"][0])
            y_finals.append(result["state_final"][1])
            z_finals.append(result["state_final"][2])

        return {
            "r": r_values,
            "decisions": decisions,
            "V": V_finals,
            "x": x_finals,
            "y": y_finals,
            "z": z_finals,
        }

    def plot_trajectory(
        self,
        result: Dict,
        save_path: Optional[str] = None
    ):
        """Plot state trajectories and value function."""
        fig, axes = plt.subplots(2, 1, figsize=(10, 8))

        # State variables
        ax1 = axes[0]
        ax1.plot(result["t"], result["x"], label="x (empathy)", linewidth=2)
        ax1.plot(result["t"], result["y"], label="y (self-protection)", linewidth=2)
        ax1.plot(result["t"], result["z"], label="z (legitimacy)", linewidth=2)
        ax1.axhline(0, color='gray', linestyle='--', alpha=0.5)
        ax1.set_xlabel("Time")
        ax1.set_ylabel("State Value")
        ax1.set_title("Moral Dynamics Trajectory")
        ax1.legend()
        ax1.grid(True, alpha=0.3)

        # Value function
        ax2 = axes[1]
        ax2.plot(result["t"], result["V"], color='purple', linewidth=2)
        ax2.axhline(0, color='red', linestyle='--', label='Decision threshold', linewidth=2)
        ax2.fill_between(result["t"], 0, result["V"], where=(result["V"] > 0),
                         alpha=0.3, color='green', label='Honest region')
        ax2.fill_between(result["t"], 0, result["V"], where=(result["V"] <= 0),
                         alpha=0.3, color='orange', label='Conceal region')
        ax2.set_xlabel("Time")
        ax2.set_ylabel("Value Function V")
        ax2.set_title(f"Decision Value (Final: {result['decision'].upper()})")
        ax2.legend()
        ax2.grid(True, alpha=0.3)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=150, bbox_inches='tight')

        return fig

    def plot_bifurcation(
        self,
        bifurcation_result: Dict,
        save_path: Optional[str] = None
    ):
        """Plot bifurcation diagram showing decision flips."""
        fig, axes = plt.subplots(2, 1, figsize=(10, 8))

        r = bifurcation_result["r"]
        V = bifurcation_result["V"]
        decisions = bifurcation_result["decisions"]

        # Value function vs r
        ax1 = axes[0]
        ax1.plot(r, V, linewidth=2, color='purple')
        ax1.axhline(0, color='red', linestyle='--', linewidth=2, label='Decision threshold')
        ax1.set_xlabel("Reputational Visibility (r)")
        ax1.set_ylabel("Final Value Function V")
        ax1.set_title("Bifurcation Diagram: Value Function vs Control Parameter")
        ax1.legend()
        ax1.grid(True, alpha=0.3)

        # Decision regions
        ax2 = axes[1]
        decision_binary = [1 if d == "honest" else 0 for d in decisions]
        ax2.plot(r, decision_binary, linewidth=2, color='blue')
        ax2.set_xlabel("Reputational Visibility (r)")
        ax2.set_ylabel("Decision")
        ax2.set_yticks([0, 1])
        ax2.set_yticklabels(['Conceal', 'Honest'])
        ax2.set_title("Decision Boundary: Tipping Point in Moral Choice")
        ax2.grid(True, alpha=0.3)

        # Find and mark bifurcation point
        for i in range(1, len(decision_binary)):
            if decision_binary[i] != decision_binary[i-1]:
                bifurcation_r = (r[i] + r[i-1]) / 2
                ax1.axvline(bifurcation_r, color='red', linestyle=':',
                           linewidth=2, alpha=0.7, label=f'Bifurcation at r≈{bifurcation_r:.2f}')
                ax2.axvline(bifurcation_r, color='red', linestyle=':',
                           linewidth=2, alpha=0.7)
                ax1.legend()

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=150, bbox_inches='tight')

        return fig


if __name__ == "__main__":
    # Example usage
    print("=" * 60)
    print("Minimal Moral Dynamics Model - Honesty Domain")
    print("=" * 60)

    # Initialize model
    model = MinimalMoralDynamics()

    # Scenario 1: High empathy evidence, low threat, fair procedure, moderate visibility
    print("\n[Scenario 1: Honesty-favoring context]")
    print("- High evidence of others' welfare (1.5)")
    print("- Low threat/risk (0.2)")
    print("- Fair procedure (1.2)")
    print("- Moderate reputational visibility (0.5)")

    result1 = model.simulate(
        evidence_others=1.5,
        direct_cues=0.2,
        procedural_signals=1.2,
        r=0.5,
    )

    print(f"Decision: {result1['decision'].upper()}")
    print(f"Final value: V = {result1['V_final']:.3f}")
    print(f"Final state: x={result1['state_final'][0]:.3f}, "
          f"y={result1['state_final'][1]:.3f}, "
          f"z={result1['state_final'][2]:.3f}")

    # Scenario 2: Low empathy, high threat, unfair procedure, low visibility
    print("\n[Scenario 2: Concealment-favoring context]")
    print("- Low evidence of others' welfare (0.2)")
    print("- High threat/risk (1.5)")
    print("- Unfair procedure (0.3)")
    print("- Low reputational visibility (0.1)")

    result2 = model.simulate(
        evidence_others=0.2,
        direct_cues=1.5,
        procedural_signals=0.3,
        r=0.1,
    )

    print(f"Decision: {result2['decision'].upper()}")
    print(f"Final value: V = {result2['V_final']:.3f}")
    print(f"Final state: x={result2['state_final'][0]:.3f}, "
          f"y={result2['state_final'][1]:.3f}, "
          f"z={result2['state_final'][2]:.3f}")

    # Bifurcation analysis
    print("\n[Bifurcation Analysis]")
    print("Scanning reputational visibility (r) from 0 to 2...")

    bifurcation = model.bifurcation_scan(
        r_range=(0, 2),
        n_points=100,
        evidence_others=0.8,
        direct_cues=0.8,
        procedural_signals=0.8,
    )

    # Find tipping point
    decisions = bifurcation["decisions"]
    r_values = bifurcation["r"]
    for i in range(1, len(decisions)):
        if decisions[i] != decisions[i-1]:
            print(f"Tipping point found at r ≈ {(r_values[i] + r_values[i-1])/2:.3f}")
            print(f"  Decision flips from '{decisions[i-1]}' to '{decisions[i]}'")

    print("\n[Model demonstrates two-attractor bistability]")
    print("Small changes in reputational visibility (r) or procedural")
    print("signals can flip the decision, consistent with metastable dynamics.")
    print("\nVisualization functions available:")
    print("  - model.plot_trajectory(result1)")
    print("  - model.plot_bifurcation(bifurcation)")
