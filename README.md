# Moral Cognition as Nonlinear Dynamics

> A research project exploring moral cognition as a metastable dynamical system to inform cognitive science and AI alignment research.

## Overview

This repository contains computational models, simulation protocols, and benchmark datasets for studying moral judgment as an emergent property of nonlinear dynamical systems. The goal is to develop repeatable R&D workflows that advance our understanding of moral adaptability, coherence, and decision-making under uncertainty.

**Status:** Phase 0 - Scoping ✓ (In Progress)

## Project Objectives

1. **Formalize morality as a control problem** under uncertainty with plural values and metastable dynamics
2. **Develop computational models** across multiple formalisms (coupled ODEs, energy-based, probabilistic graphical models)
3. **Create benchmark datasets** and evaluation metrics for moral adaptability and coherence
4. **Build bridges to LLM research** through data interfaces, moral critics, and curriculum design

This is a **research project** producing open science artifacts, not a deployment system.

## Core Hypotheses

- **H1 (Metastability → Adaptability):** Systems with metastable attractors achieve higher adaptability without chaos than fixed-rule models
- **H2 (Bifurcations → Sensitivity):** Bifurcation structures predict human sensitivity to small context changes in moral dilemmas
- **H3 (Free Energy → Calibration):** Minimizing "moral free energy" correlates with reduced regret and better confidence calibration

## Repository Structure

```
moral-dynamics/
├── README.md                          # This file
├── Documentation/                     # Conceptual and theoretical docs
│   ├── Research Pipeline & Artifacts.md
│   ├── Computational Modeling.md
│   ├── Applied AI + Ethical Frameworks.md
│   └── Project Overview.md
├── experiments/
│   ├── phase0_scoping/               # Phase 0: Concept note, schema
│   ├── phase1_pilot/                 # Phase 1: Pilot simulations
│   ├── phase2_human_alignment/       # Phase 2: Behavioral validation
│   └── phase3_llm_bridge/            # Phase 3: LLM interfaces
├── src/                              # Source code (future phases)
│   ├── simulators/                   # Dynamical system implementations
│   ├── scenarios/                    # Scenario loader and validator
│   ├── metrics/                      # Metric computations
│   ├── critic/                       # LLM evaluation module
│   ├── curriculum/                   # Difficulty modeling
│   └── utils/                        # Helpers and visualization
├── data/
│   ├── scenarios/catalog_v0.1/       # Scenario catalog
│   ├── trajectories/                 # Simulation outputs
│   └── baselines/                    # Reference results
├── tests/                            # Unit and integration tests
├── scripts/                          # Analysis and experiment runners
└── results/                          # Figures, tables, reports
```

## Current Phase: Phase 0 - Scoping

**Timeline:** Weeks 1-2

**Deliverables:**
- [x] Repository setup
- [ ] Concept note (moral cognition as metastable control)
- [ ] Scenario schema v0.1
- [ ] 10 example scenarios

See [experiments/phase0_scoping/](experiments/phase0_scoping/) for deliverables.

## Quick Start

*Note: Implementation begins in Phase 1. Phase 0 focuses on conceptual foundations.*

### Prerequisites
- Python 3.10+
- Git

### Installation (Future)
```bash
# Clone repository
git clone <repository-url>
cd moral-dynamics

# Install dependencies (when available)
pip install -r requirements.txt
```

## Research Pipeline

This project follows a 5-phase research pipeline:

| Phase | Duration | Key Outputs |
|-------|----------|-------------|
| **Phase 0: Scoping** | Weeks 1-2 | Concept note, scenario schema v0.1, repository |
| **Phase 1: Formal Specs** | Weeks 3-6 | Model specs, metrics definitions, scenario catalog v1.0 |
| **Phase 2: Pilot Sims** | Weeks 7-10 | Pilot simulator, experiment results, metric profiles |
| **Phase 3: Human Alignment** | Weeks 11-16 | Validation report, registered report submission |
| **Phase 4: LLM Bridge** | Weeks 17-22 | Trajectory dataset, moral critic, benchmark v1.0 |

See [Documentation/Research Pipeline & Artifacts.md](Documentation/Research%20Pipeline%20%26%20Artifacts.md) for complete details.

## Documentation

- **[Research Pipeline & Artifacts](Documentation/Research%20Pipeline%20%26%20Artifacts.md)** - Complete research workflow and deliverables
- **[Computational Modeling](Documentation/Computational%20Modeling.md)** - Technical specifications and architecture
- **[Applied AI + Ethical Frameworks](Documentation/Applied%20AI%20%2B%20Ethical%20Frameworks.md)** - Ethics, metrics, and governance
- **[Project Overview](Documentation/Project%20Overview.md)** - Theoretical foundations

## Contributing

This is an open research project. Contributions welcome!

- **Issues:** Report bugs, suggest scenarios, propose metrics
- **Pull Requests:** Improve documentation, add scenarios, fix bugs
- **Discussions:** Share ideas, ask questions, collaborate

See CONTRIBUTING.md (coming soon) for guidelines.

## Ethics & Responsible Use

**Important:** This is a research tool for studying moral cognition, NOT a moral authority or decision-making system.

**Non-Use Commitments:**
- No surveillance or punishment applications
- No coercive decision-making (employment, social credit, automated sentencing)
- No deployment without extensive human oversight and ethical review

See [Documentation/Applied AI + Ethical Frameworks.md](Documentation/Applied%20AI%20%2B%20Ethical%20Frameworks.md) for full ethical guidelines.

## License

- **Code:** MIT License (TBD)
- **Data:** CC BY 4.0 (TBD)
- **Documentation:** CC BY 4.0

## Citation

```bibtex
@software{moral_dynamics_2025,
  title = {Moral Cognition as Nonlinear Dynamics},
  author = {[Author Names]},
  year = {2025},
  url = {https://github.com/[username]/moral-dynamics}
}
```

## Contact

For questions, collaborations, or feedback:
- GitHub Issues: [Repository Issues]
- Email: [Contact Email]

## Acknowledgments

This project builds on foundational work in:
- Moral psychology and moral foundations theory
- Dynamical systems theory and complexity science
- Active inference and predictive processing
- AI safety and alignment research

---

**Status:** 🚧 Phase 0 - Scoping in progress
**Last Updated:** 2025-11-11
