# Dynamical Systems Models - Track A

This directory contains implementations of moral cognition as dynamical systems.

## Minimal Moral Dynamics Model

**Location**: `models/minimal_moral_dynamics.py`

### Overview

A 3-variable, two-attractor system modeling moral decisions in the **honesty domain** (honest vs conceal choices).

Based on the specification from your conversation, this model implements:
- Coupled nonlinear ODEs with sigmoid activation
- Metastable attractors representing moral orientations
- Bifurcation analysis to identify tipping points
- Value function for decision-making

### State Variables

| Variable | Name | Description |
|----------|------|-------------|
| **x** | Empathy/other-regard | Sensitivity to others' welfare and needs |
| **y** | Self-protection/risk | Concern for personal safety and consequences |
| **z** | Legitimacy | Perceived fairness and procedural justice |

### Control Parameter

| Parameter | Name | Description |
|-----------|------|-------------|
| **r** | Reputational visibility | Audience size, social scrutiny |

### Dynamics

The system evolves according to:

```
ẋ = αₓ σ(wₑₓ·evidence_others - wₑᵧy + wₐᵤᵤz) - βₓx
ẏ = αᵧ σ(wᵧₓ·direct_cues - wᵧₓₓ - wᵧᵧz) - βᵧy
ż = αᵧ σ(wᵧₐ·procedural_signals + wₐᵤᵤr - wᵧₓᵧ) - βᵧz
```

Where:
- `σ(u) = tanh(u)` is the nonlinear activation function
- `α` coefficients control time scales
- `w` coefficients control coupling strengths
- `β` coefficients provide damping

### Decision Rule

Decision emerges from the value function:

```
V = γ₁x + γ₂z + γ₃r - γ₄y
```

- **V > 0** → Honest
- **V < 0** → Conceal

### Key Features

**✓ Two-Attractor Bistability**
- "Honest" basin: high empathy (x), low self-protection (y), high legitimacy (z)
- "Conceal" basin: low empathy, high self-protection, low legitimacy
- Demonstrates metastability (temporary stability + reconfiguration capacity)

**✓ Context-Dependent Decisions**
- Same initial state can lead to different decisions depending on inputs
- Empathy evidence and procedural fairness push toward honesty
- Threat cues push toward concealment

**✓ Bifurcation/Tipping Points**
- Small changes in control parameter (r) can flip decisions
- Identifies moral "crisis zones" where decisions are fragile

**✓ Nonlinear Dynamics**
- Cross-inhibition between x and y creates competition
- Feedback loops enable rapid reconfiguration
- Sigmoid nonlinearity produces soft saturation

## Quick Start

### Basic Usage

```python
from dynamical.models.minimal_moral_dynamics import MinimalMoralDynamics

# Initialize model
model = MinimalMoralDynamics()

# Simulate a scenario
result = model.simulate(
    evidence_others=1.5,    # High empathy cues
    direct_cues=0.2,        # Low threat
    procedural_signals=1.2, # Fair procedure
    r=0.5,                  # Moderate visibility
)

print(f"Decision: {result['decision']}")
print(f"Value: V = {result['V_final']:.3f}")
```

### Run Demo

```bash
# Install dependencies
pip install -r requirements.txt

# Run comprehensive demo
python scripts/demo_minimal_model.py
```

This will:
1. Test the model on diverse scenarios
2. Perform bifurcation analysis
3. Identify attractors
4. Run perturbation sensitivity tests
5. Generate visualizations

### Visualizations Generated

The demo creates 4 plots in `results/dynamical_models/`:

1. **trajectory_honest.png** - State evolution in honesty-favoring context
2. **trajectory_conceal.png** - State evolution in concealment-favoring context
3. **bifurcation_diagram.png** - Decision flips vs control parameter
4. **phase_space.png** - 2D projection showing decision basins

## Model Validation

### Tested Behaviors

✅ **Scenario-dependent decisions**
- Honesty-favoring contexts → honest decisions
- Concealment-favoring contexts → conceal decisions

✅ **Bistability**
- System has two distinct attractors
- Basins of attraction separate initial conditions

✅ **Bifurcation**
- Control parameter (r) induces decision flips
- Identifies tipping points

✅ **Robustness**
- Small perturbations don't flip decisions far from bifurcation
- Near bifurcation points, decisions are sensitive

### Next Steps for Validation

1. **Human behavioral alignment**
   - Compare to empirical data on honesty/deception
   - Test predictions about visibility effects
   - Validate bifurcation predictions

2. **Parameter fitting**
   - Fit model to human choice data
   - Estimate coupling weights from experiments
   - Cross-validate on held-out scenarios

3. **Metric computation**
   - Coherence: variance of V over time
   - Adaptability: success on context shifts
   - Stability: Lyapunov exponents

## Architecture

```
src/dynamical/
├── models/
│   └── minimal_moral_dynamics.py    # Core model implementation
├── simulators/                       # (Future) Additional simulators
├── metrics/                          # (Future) Metric computations
└── analysis/                         # (Future) Analysis tools
```

## Extending the Model

### Add More State Variables

The framework supports arbitrary dimensions. To add new state variables:

1. Extend `dynamics()` method with new equations
2. Update `value_function()` if needed
3. Add coupling terms between new and existing variables

### Add More Domains

To model other moral domains (fairness, loyalty, etc.):

1. Reinterpret state variables for new domain
2. Adjust coupling weights
3. Modify input signals
4. Test on domain-specific scenarios

### Implement Alternative Formalisms

Current: Coupled ODEs with sigmoid activation

Future:
- Energy-based model (gradient descent on moral free energy)
- Probabilistic graphical model (Bayesian inference)
- Neural ODE (learnable dynamics)

## Theory Connection

This minimal model implements key concepts from the **metastable dynamics** framework:

| Theoretical Concept | Implementation |
|---------------------|----------------|
| **Metastable attractors** | Two basins (honest/conceal) with soft boundaries |
| **Bifurcation** | Control parameter (r) induces decision flips |
| **Moral free energy** | Value function V minimizes conflict |
| **Affect-cognition coupling** | x (empathy) and y (self-protection) mutually inhibit |
| **Context modulation** | Input signals reconfigure attractor landscape |

## References

**Theoretical Foundation**:
- See `experiments/phase0_scoping/Concept_Note.md`
- See `Documentation/Project Overview.md`

**Specification**:
- Based on conversation image: 3-variable, two-attractor honesty model
- Equations match provided specification

## Contact

For questions about this model:
- See main project README
- Open GitHub issue
- Review documentation in `Documentation/`

---

**Status**: ✅ Minimal model implemented and tested
**Next**: Expand to additional domains, fit to human data, compute metrics
