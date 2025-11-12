# Moral Cognition as Computational Dynamics: A Neurosymbolic Framework for AI Alignment

> Modeling moral cognition as a metastable dynamical system and implementing it as a neurosymbolic AI architecture to align AI systems with human values.

---

## Overview

This repository contains a **dual-track research program** that addresses AI moral alignment through both theoretical understanding and practical implementation:

**🔬 Theory Track**: Computational models formalizing moral judgment as a nonlinear dynamical system with metastable attractors, capturing how humans balance intuition and deliberation.

**🛠️ Implementation Track**: Neurosymbolic AI architecture combining neural networks (intuitive moral perception) with symbolic reasoning (explicit ethical principles) for aligned decision-making.

Together, these approaches create a scientifically grounded, practically deployable framework for AI systems that can perceive, reason about, and explain moral decisions.

**Status:** Phase 0 ✓ Complete | Phase 1 - Dual Track Development (Starting)

---

## The Problem: AI Moral Alignment

AI systems increasingly influence decisions with moral consequences—resource allocation, content moderation, automated interventions. Yet current approaches fall short:

- **Data-driven models (LLMs)**: Reflect moral patterns in training data but don't reason about them; inconsistent and opaque
- **Rule-based systems**: Rigid, fail to adapt to context or handle value conflicts
- **Utility maximization**: Collapses plural values into single metrics; vulnerable to reward hacking

**What's needed**: AI that can perceive moral salience, reason about ethical principles, balance competing values, adapt to context while maintaining coherence, and explain decisions transparently.

---

## Our Approach: Dual-Track Research Program

### 🔬 Track A: Dynamical Systems Model
**Goal**: Understand moral cognition as a metastable control problem

**Method**: Mathematical modeling (coupled ODEs, energy-based models, probabilistic graphical models)

**Key Insight**: Moral flexibility without relativism emerges from **metastable attractors**—temporary stability within coherent moral orientations combined with the capacity to reconfigure when context demands it.

**Deliverables**:
- Formal mathematical specifications
- Validated computational models
- Behavioral benchmark reproduction
- Scientific publications

### 🛠️ Track B: Neurosymbolic AI Architecture
**Goal**: Build practical AI system for moral alignment

**Method**: Hybrid architecture combining neural perception with symbolic reasoning

**Key Innovation**: Mirrors human dual-process cognition—System 1 (fast intuition via neural nets) + System 2 (deliberate reasoning via symbolic logic) + Meta-Controller (integration and escalation).

**Deliverables**:
- Working prototype (6-10 weeks)
- Moral critic for LLM outputs
- Explainable decision system
- Open-source tools

### 🔗 Integration
Both tracks share:
- Scenario catalog and schema
- Validation benchmarks
- Theoretical foundations
- Practical goal: aligned AI systems

**Synergy**: Neural layer learns moral features → become state variables in dynamical model; Symbolic rules → constraints in state space; Meta-controller → implements metastability computationally.

---

## Core Hypotheses

### H1: Metastability → Adaptability
Systems with metastable attractors achieve higher adaptability without chaos than fixed-rule models

### H2: Bifurcations → Context Sensitivity
Bifurcation structures predict human sensitivity to small context changes in moral dilemmas

### H3: Free Energy → Calibration
Minimizing "moral free energy" correlates with reduced regret and better confidence calibration

**Validation**: Both tracks test these hypotheses through different methods (mathematical simulation vs. neurosymbolic system performance)

---

## Neurosymbolic Architecture

```
┌─────────────────────────────────────────────┐
│         EXPLANATION LAYER                   │
│  Human-readable rationales & uncertainty    │
└─────────────────────────────────────────────┘
                    ▲
┌─────────────────────────────────────────────┐
│        META-CONTROLLER (Arbiter)            │
│  • Integrate neural + symbolic outputs      │
│  • Balance competing moral frameworks       │
│  • Manage uncertainty and conflict          │
│  • Implement metastable dynamics            │
└─────────────────────────────────────────────┘
         ▲                        ▲
┌──────────────────┐   ┌─────────────────────┐
│ NEURAL LAYER     │   │ SYMBOLIC LAYER      │
│ (Intuition)      │   │ (Deliberation)      │
│                  │   │                     │
│ • Moral salience │   │ • Ethical rules     │
│ • Context features│   │ • Logic reasoning   │
│ • Pattern match  │   │ • Counterfactuals   │
│ • "Moral hunches"│   │ • Constraint check  │
└──────────────────┘   └─────────────────────┘
         ▲                        ▲
         └────────┬───────────────┘
              ┌──────────┐
              │ SCENARIO │
              └──────────┘
```

**Key Features**:
- **Dual processing**: Fast intuition + slow deliberation (like humans)
- **Moral pluralism**: Multiple ethical frameworks (utilitarian, deontological, care-based)
- **Transparency**: Causal traces explain which features and rules mattered
- **Escalation**: Automatic detection of high-stakes or ambiguous scenarios
- **Adaptability**: Context-sensitive while maintaining coherent values

---

## Repository Structure

```
moral-dynamics/
├── README.md                          # This file
├── Documentation/
│   ├── Project Overview.md            # Theoretical foundations
│   ├── Neurosymbolic Moral AI Framework.md  # NEW: NS architecture
│   ├── Integration Analysis.md        # NEW: Dual-track strategy
│   ├── Research Pipeline & Artifacts.md
│   ├── Computational Modeling.md
│   └── Applied AI + Ethical Frameworks.md
├── experiments/
│   ├── phase0_scoping/               # ✅ COMPLETE
│   │   ├── Concept_Note.md           # 15-page foundational document
│   │   └── PHASE0_SUMMARY.md         # Completion report
│   ├── phase1_formal_specs/          # Track A: Dynamical models
│   ├── phase1_neurosymbolic/         # Track B: NS prototype
│   ├── phase2_pilot_sims/            # Track A continues
│   ├── phase3_validation/            # Both tracks validate
│   └── phase4_llm_integration/       # Both tracks converge
├── src/
│   ├── dynamical/                    # Track A: Dynamical simulators
│   │   ├── simulators/               # ODE, energy-based, PGM
│   │   ├── metrics/                  # Coherence, adaptability, etc.
│   │   └── analysis/                 # Bifurcation, stability
│   ├── neurosymbolic/                # Track B: NS architecture
│   │   ├── neural_layer/             # Feature extraction
│   │   ├── symbolic_layer/           # Ethical reasoning
│   │   ├── meta_controller/          # Integration + escalation
│   │   └── explanation/              # Rationale generation
│   ├── scenarios/                    # SHARED: Loader & validator
│   ├── critic/                       # SHARED: Moral critic (Phase 4)
│   └── utils/                        # SHARED: Helpers & viz
├── data/
│   ├── scenarios/
│   │   ├── scenario_schema_v0.1.json # Dilemma specification
│   │   ├── SCHEMA_DOCUMENTATION.md   # 15-page guide
│   │   └── catalog_v0.1/             # 11 diverse scenarios
│   ├── neural_annotations/           # Track B: Feature labels
│   ├── trajectories/                 # Track A: Simulation outputs
│   └── baselines/                    # Both tracks: Reference results
├── tests/                            # Unit and integration tests
├── scripts/                          # Experiment runners
└── results/
    ├── dynamical_models/             # Track A results
    ├── neurosymbolic_system/         # Track B results
    └── integrated_validation/        # Cross-validation
```

---

## Research Pipeline: Parallel Tracks

| Phase | Duration | Track A: Dynamical | Track B: Neurosymbolic | Integration |
|-------|----------|-------------------|----------------------|-------------|
| **Phase 0** | ✅ Done | Concept note, hypotheses | Scenario schema v0.1 | Shared foundation |
| **Phase 1** | Weeks 3-6 | Formal model specs (ODEs, energy, PGM) | **Pilot prototype** (neural + symbolic + meta) | Neural features → dynamical states |
| **Phase 2** | Weeks 7-10 | Pilot simulations, bifurcation analysis | Prototype testing, expansion | Compare outputs on shared scenarios |
| **Phase 3** | Weeks 11-16 | Human behavioral validation | Real-world scenario performance | Joint validation benchmarks |
| **Phase 4** | Weeks 17-22 | Model comparison, registered report | LLM integration, moral critic | Unified benchmark suite |

**Timeline**:
- **Fast track to prototype**: 6-10 weeks (Track B)
- **Full research program**: 6-12 months (both tracks)

---

## Phase 0 Deliverables ✅ COMPLETE

### 1. Repository Infrastructure
- Complete folder structure
- Version control (Git)
- Documentation framework

### 2. Scenario Schema v0.1
- **JSON Schema** ([scenario_schema_v0.1.json](data/scenarios/scenario_schema_v0.1.json))
  - Quantitative features: stakes, harm severity, uncertainty, time pressure
  - Moral foundations: harm/care, fairness, loyalty, authority, purity, autonomy, dignity
  - Decision options with consequences
- **Documentation** ([SCHEMA_DOCUMENTATION.md](data/scenarios/SCHEMA_DOCUMENTATION.md))
  - 15-page comprehensive guide
  - Field-by-field specifications with examples
  - Quality checklist and design principles

### 3. Scenario Catalog v0.1
11 diverse moral dilemmas spanning categories:
- Sacrificial dilemmas (trolley variants)
- Resource allocation (medical triage, kidney allocation)
- Fairness conflicts (ultimatum game)
- Loyalty vs. fairness (nepotism)
- Authority conflicts (Milgram variant)
- Whistleblowing (corporate fraud)
- Purity/autonomy (organ consent)
- Deception (life-saving lie)
- Prosocial risk (rescue)

**Location**: [data/scenarios/catalog_v0.1/](data/scenarios/catalog_v0.1/)

### 4. Conceptual Foundations
- **Concept Note** ([experiments/phase0_scoping/Concept_Note.md](experiments/phase0_scoping/Concept_Note.md))
  - 15-page foundational document
  - Problem framing: morality as metastable control
  - Core hypotheses (H1-H3) with testable predictions
  - Modeling approaches (4 formalisms)
  - Validation strategy, ethical considerations

- **Neurosymbolic Framework** ([Documentation/Neurosymbolic Moral AI Framework.md](Documentation/Neurosymbolic%20Moral%20AI%20Framework.md))
  - 32-page architecture specification
  - Four-layer system design
  - 6-10 week implementation plan
  - Applications and risk analysis

- **Integration Analysis** ([Documentation/Integration Analysis - Neurosymbolic and Dynamical Approaches.md](Documentation/Integration%20Analysis%20-%20Neurosymbolic%20and%20Dynamical%20Approaches.md))
  - Dual-track strategy rationale
  - Synergies and coordination plan
  - Updated project roadmap

### 5. Phase Summary
- **PHASE0_SUMMARY.md** ([experiments/phase0_scoping/PHASE0_SUMMARY.md](experiments/phase0_scoping/PHASE0_SUMMARY.md))
  - Complete deliverable checklist
  - Statistics and achievements
  - Next steps for Phase 1

**Statistics**: 15 documents created | ~45 pages of documentation | 11 scenarios | 3 hypotheses with 9+ predictions

---

## Quick Start

### For Researchers

**Explore the theoretical foundations**:
1. Read [Concept Note](experiments/phase0_scoping/Concept_Note.md) - Core hypotheses and approach
2. Review [Project Overview](Documentation/Project%20Overview.md) - Theoretical framework
3. Examine [Research Pipeline](Documentation/Research%20Pipeline%20%26%20Artifacts.md) - Full methodology

**Work with scenarios**:
1. Read [Schema Documentation](data/scenarios/SCHEMA_DOCUMENTATION.md)
2. Browse [Scenario Catalog](data/scenarios/catalog_v0.1/)
3. Create new scenarios using the schema

### For AI Engineers

**Build with neurosymbolic architecture**:
1. Read [Neurosymbolic Framework](Documentation/Neurosymbolic%20Moral%20AI%20Framework.md) - Architecture specification
2. Review [Integration Analysis](Documentation/Integration%20Analysis%20-%20Neurosymbolic%20and%20Dynamical%20Approaches.md) - Implementation strategy
3. Follow 6-10 week pilot plan (Phase 1, Track B)

### Prerequisites
- Python 3.10+
- Git
- (Track B) Access to LLM API or fine-tuning infrastructure
- (Track A) Scientific computing libraries (NumPy, SciPy, matplotlib)

### Installation (Coming Soon)
```bash
# Clone repository
git clone <repository-url>
cd moral-dynamics

# Install dependencies
pip install -r requirements.txt

# Run tests
pytest tests/
```

---

## Documentation

### Core Documents
- **[Neurosymbolic Moral AI Framework](Documentation/Neurosymbolic%20Moral%20AI%20Framework.md)** - Architecture, implementation plan, applications
- **[Integration Analysis](Documentation/Integration%20Analysis%20-%20Neurosymbolic%20and%20Dynamical%20Approaches.md)** - Dual-track strategy and synergies
- **[Concept Note](experiments/phase0_scoping/Concept_Note.md)** - Theoretical foundations and hypotheses

### Reference Documents
- **[Research Pipeline & Artifacts](Documentation/Research%20Pipeline%20%26%20Artifacts.md)** - Complete research workflow
- **[Computational Modeling](Documentation/Computational%20Modeling.md)** - Technical specifications
- **[Applied AI + Ethical Frameworks](Documentation/Applied%20AI%20%2B%20Ethical%20Frameworks.md)** - Ethics, metrics, governance
- **[Project Overview](Documentation/Project%20Overview.md)** - Foundational theory

### Scenario Resources
- **[Schema Documentation](data/scenarios/SCHEMA_DOCUMENTATION.md)** - How to create scenarios
- **[Scenario Catalog v0.1](data/scenarios/catalog_v0.1/)** - Example dilemmas

---

## Applications

### 1. AI Governance
Transparent moral reasoning for automated decision systems (content moderation, resource allocation, autonomous systems)

### 2. LLM Alignment
- Moral critic: Evaluate and improve LLM ethical reasoning
- Training data: Labeled trajectories with ethical justifications
- Benchmark suite: Test LLM moral consistency and adaptability

### 3. Education & Policy
- Ethics education with interactive case studies
- Policy simulation to predict moral responses
- Professional training (medical, legal, business ethics)

### 4. Human-AI Collaboration
Support moral deliberation in healthcare, legal, corporate, and crisis management contexts

---

## Contributing

This is an **open research project**. Contributions welcome!

### How to Contribute
- **Scenarios**: Suggest or create new moral dilemmas using our schema
- **Validation**: Provide behavioral data or expert annotations
- **Implementation**: Contribute to Track A (dynamical models) or Track B (neurosymbolic system)
- **Documentation**: Improve guides, add tutorials, fix errors
- **Feedback**: Report issues, suggest improvements, share ideas

### Contribution Areas
- 📊 **Data**: Expand scenario catalog, add cultural variants
- 🔬 **Theory**: Refine formal models, propose new hypotheses
- 💻 **Code**: Implement simulators, metrics, explainability tools
- 📚 **Docs**: Write tutorials, create visualizations
- 🧪 **Testing**: Validate models, run experiments

See CONTRIBUTING.md (coming soon) for detailed guidelines.

---

## Ethics & Responsible Use

### Important Framing

This is a **research tool** for studying moral cognition and developing AI alignment methods—NOT:
- ❌ A moral authority or oracle
- ❌ An automated decision-making system for high-stakes choices
- ❌ A replacement for human moral judgment

### Non-Use Commitments

**Prohibited Applications**:
- Surveillance or punishment systems
- Coercive decision-making (employment screening, social credit, automated sentencing)
- Manipulation of vulnerable populations
- Deployment without extensive human oversight and ethical review

### Research Ethics
- Cultural humility: Acknowledge WEIRD bias in initial scenarios
- Transparency: Document assumptions, limitations, and failure modes
- Fairness: Monitor and mitigate group disparities
- Privacy: Minimal data collection, secure handling, informed consent
- Oversight: Independent ethics board review for any real-world applications

See [Applied AI + Ethical Frameworks](Documentation/Applied%20AI%20%2B%20Ethical%20Frameworks.md) for complete ethical guidelines.

---

## Success Criteria

### Scientific Success
- [ ] Reproduce ≥5 human moral psychology effects (time pressure, trolley gap, ingroup bias, etc.)
- [ ] Validate ≥1 hypothesis (H1, H2, or H3) with strong evidence (p < 0.05 or BF > 10)
- [ ] Publish registered report or full paper in peer-reviewed venue
- [ ] Demonstrate interpretability (causal traces explain >80% of decision variance)

### Technical Success
- [ ] Working neurosymbolic prototype (6-10 weeks, Track B)
- [ ] Stable dynamical simulations across parameter regimes (Track A)
- [ ] Metrics achieve test-retest reliability >0.9
- [ ] Neural layer >80% accuracy on moral feature extraction
- [ ] Explanations rated understandable by naive raters (<5 min)

### Impact Success
- [ ] Open-source release enables independent replication (<1 week)
- [ ] ≥3 external labs use scenarios or benchmark
- [ ] LLM researchers adopt moral critic or curriculum tools
- [ ] Public repository with ≥50 stars (community interest)
- [ ] ≥5 citations within 2 years of publication

### Integration Success
- [ ] Both tracks converge on core predictions
- [ ] Cross-validation shows complementary strengths
- [ ] Unified benchmark suite for moral AI evaluation
- [ ] Joint publication demonstrating synergy

---

## Roadmap

### ✅ Phase 0: Scoping (Weeks 1-2) - COMPLETE
- Conceptual foundations (dynamical systems + neurosymbolic)
- Scenario schema v0.1 and catalog (11 scenarios)
- Repository structure and documentation

### 🔄 Phase 1: Dual-Track Development (Weeks 3-6) - STARTING
**Track A**: Formal mathematical specifications (ODEs, energy-based, PGM)
**Track B**: Neurosymbolic pilot prototype (neural + symbolic + meta-controller)
**Integration**: Neural features inform dynamical states; shared scenario validation

### 📅 Phase 2: Pilot Systems (Weeks 7-10)
**Track A**: Implement dynamical simulator, run parameter sweeps
**Track B**: Test prototype on full catalog, generate explanations
**Integration**: Compare decisions on shared scenarios, analyze divergence

### 📅 Phase 3: Validation (Weeks 11-16)
**Track A**: Human behavioral benchmarks, hypothesis testing
**Track B**: Real-world scenario performance, expert evaluation
**Integration**: Joint validation suite, cross-approach comparison

### 📅 Phase 4: Integration & Release (Weeks 17-22)
**Track A**: Model comparison, registered report submission
**Track B**: LLM integration, moral critic deployment
**Integration**: Unified benchmark, open-source release, publications

---

## Citation

```bibtex
@software{moral_dynamics_2025,
  title = {Moral Cognition as Computational Dynamics: A Neurosymbolic Framework for AI Alignment},
  author = {[Author Names]},
  year = {2025},
  url = {https://github.com/[username]/moral-dynamics},
  note = {Dual-track research program combining dynamical systems theory with neurosymbolic AI architecture}
}
```

---

## License

- **Code**: MIT License (TBD)
- **Data**: CC BY 4.0 (TBD)
- **Documentation**: CC BY 4.0

---

## Contact

For questions, collaborations, or feedback:
- **GitHub Issues**: [Repository Issues]
- **Email**: [Contact Email]
- **Discussions**: [GitHub Discussions]

---

## Acknowledgments

This project builds on foundational work in:
- **Moral Psychology**: Moral foundations theory, dual-process models, social intuitionism
- **Dynamical Systems**: Metastability, bifurcation theory, nonlinear control
- **AI Alignment**: LLM safety, value learning, interpretability, oversight
- **Neurosymbolic AI**: Hybrid reasoning, knowledge graphs, explainable AI
- **Cognitive Science**: Active inference, predictive processing, embodied cognition

Special thanks to researchers advancing moral AI, AI safety, and computational ethics.

---

**Status**: 🚀 Phase 0 Complete | Phase 1 Dual-Track Starting
**Last Updated**: 2025-11-11
**Next Milestone**: Neurosymbolic prototype (6-10 weeks) + Formal model specs (4 weeks)
