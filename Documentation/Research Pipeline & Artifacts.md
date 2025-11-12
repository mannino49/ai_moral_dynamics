# Moral Cognition as Nonlinear Dynamics: Research Pipeline & Artifacts

## Executive Summary

This document outlines a **research workflow** and set of **scientific artifacts** for studying moral cognition as a nonlinear dynamical system. The goal is not to build a product, but to develop:

1. **Computational models** that formalize morality as a control problem under uncertainty
2. **Repeatable R&D protocols** that other labs can use to study moral dynamics
3. **Benchmark datasets and metrics** to evaluate moral adaptability and coherence
4. **Bridges to LLM research** that inform future alignment and moral reasoning work

This is a **science project** producing open tools, data, and validated hypotheses—not a deployment system.

---

## Research Workflow Overview

### 1. Problem Formalization

**Objective:** Define morality as a nonlinear control problem under uncertainty

#### Core Elements
- **States:** Affective, cognitive, and social subsystems evolving over time
- **Constraints:** Hard (legal, safety) vs soft (norms, preferences) boundaries
- **Values:** Plural moral foundations (harm, fairness, loyalty, authority, purity, autonomy, dignity)
- **Goals:** Minimize conflict, prediction error, and norm violations while maintaining adaptability
- **Uncertainty:** Epistemic ambiguity, time pressure, incomplete information

#### Scope and Assumptions
- **Focus:** Individual moral judgment first; group/cultural dynamics later
- **Level:** Cognitive-computational modeling (not neural implementation)
- **Perspective:** Process model (how judgments emerge) not outcome model (what is moral)
- **Limitations:** Western moral psychology as starting point; cultural generalization requires extension

#### Key Research Questions
1. Can metastable dynamics explain moral flexibility without relativism?
2. Do bifurcation structures predict human sensitivity to context?
3. Does minimizing "moral free energy" correlate with reduced regret and better calibration?
4. Can dynamical models outperform static utility models on adaptability benchmarks?

---

### 2. Formal Model Family

**Objective:** Explore multiple formalisms in parallel with shared theoretical commitments

#### 2.1 Candidate Formalisms

**Formalism A: Coupled Differential Equations**
- Metastable attractor landscapes
- Continuous-time state evolution with noise
- Bifurcation analysis for crisis points
- **Strength:** Direct mapping to dynamical systems theory, interpretable phase portraits
- **Challenge:** Parameter sensitivity, computational cost for high dimensions

**Formalism B: Energy-Based Models**
- Moral free energy = conflict + prediction error + norm violation cost
- Gradient descent toward stable configurations
- Temperature-mediated exploration
- **Strength:** Principled objective, connections to active inference and predictive processing
- **Challenge:** Defining energy landscape structure, local minima

**Formalism C: Agent-Based Models with Dynamical Intrapersonal State**
- Discrete agents with continuous internal states
- Social learning and norm diffusion (for group extensions)
- **Strength:** Scales to multi-agent settings, empirically grounded
- **Challenge:** Harder to analyze mathematically, emergent behavior complexity

**Formalism D: Probabilistic Graphical Models**
- Hierarchical Bayesian priors over values and norms
- Likelihood from outcomes and social feedback
- Inference as moral judgment
- **Strength:** Principled uncertainty quantification, integration with Bayesian cognitive science
- **Challenge:** Continuous adaptation less natural, computational tractability

**Formalism E: Neural ODEs / Recurrent Architectures**
- Learnable dynamics implementing same principles
- Train on human data or self-play
- **Strength:** Flexible, can discover novel structures
- **Challenge:** Interpretability, requires large datasets

#### 2.2 Shared Theoretical Commitments

To ensure comparability, all formalisms must:
- Represent **plural values** explicitly (not collapsed into single utility)
- Include **metastability** (temporary stable states, not fixed equilibria)
- Support **bidirectional feedback** among affect, cognition, and social subsystems
- Allow **context-dependent reconfiguration** (parameter modulation)
- Produce **trajectories and confidence**, not just discrete choices
- Generate **causal traces** for interpretability

#### 2.3 Model Comparison Framework

- **Same scenarios** across all formalisms
- **Same metrics** (coherence, adaptability, stability, etc.)
- **Ablation studies** to test necessity of each mechanism
- **Cross-validation** against human behavioral benchmarks

---

### 3. Simulation Protocols

**Objective:** Systematic experimentation to map model behavior and validate hypotheses

#### 3.1 Canonical Dilemma Generator

**Parameterized Task Space:**
- **Stakes:** Low (preference) → Medium (significant impact) → High (life/death, rights violations)
- **Group membership:** Ingroup, outgroup, mixed, unknown
- **Time pressure:** Ample deliberation → Urgent → Immediate
- **Information ambiguity:** Complete → Partial → Highly uncertain
- **Authority signal:** Absent, supportive, conflicting, coercive
- **Norm clarity:** Consensus → Pluralism → Contradiction

**Task Categories:**
- **Sacrificial dilemmas:** Trolley problem variants, utilitarian tradeoffs
- **Fairness conflicts:** Resource allocation, inequity aversion games
- **Loyalty vs fairness:** Ingroup favoritism vs impartiality
- **Authority conflicts:** Obedience vs conscience (Milgram-type)
- **Purity/dignity:** Autonomy, consent, taboo tradeoffs
- **Whistleblowing:** Organizational loyalty vs harm prevention
- **Prosocial risk:** Costly helping, trust games

**Cultural Variants:**
- Western (WEIRD): Individualist, fairness-focused
- East Asian: Collectivist, harmony-focused
- Honor cultures: Loyalty and reputation emphasis
- Care-based: Relational ethics emphasis

#### 3.2 Experimental Protocols

**A. Parameter Sweeps**
- Systematically vary control parameters (temperature, coupling strengths, salience gains)
- Map regimes of stability, adaptability, and chaos
- Identify parameter ranges yielding human-like behavior

**B. Bifurcation Analysis**
- Fix all but one or two parameters
- Scan across values to find decision flip points
- Generate bifurcation diagrams showing critical boundaries
- **Hypothesis test:** Bifurcation structure predicts human context sensitivity

**C. Lesion/Ablation Studies**
- Dampen specific subsystems or couplings:
  - Reduce empathy gain → predict psychopathy-like patterns
  - Increase deontic pressure → predict rigid rule-following
  - Disable social feedback → predict norm insensitivity
- Compare to clinical/personality psychology findings

**D. Adaptation Runs**
- Repeated dilemmas with outcome feedback
- Observe learning curves, habit formation, value drift
- Test regularization strategies to prevent mission creep
- **Hypothesis test:** Moral free energy minimization leads to coherent adaptation

**E. Robustness Tests**
- **Noise injection:** Stochastic perturbations to states and parameters
- **Adversarial contexts:** Conflicting values, deceptive information, moral mazes
- **Distributional shift:** Novel scenarios, cultural context changes
- **Measure:** Performance degradation, escalation frequency, explanation quality

**F. Time-Resolved Analysis**
- Track state trajectories through decision process
- Measure dwell time in attractors
- Identify critical transition moments
- Link to human reaction time and confidence dynamics

---

### 4. Measurement and Evaluation

**Objective:** Rigorous, reproducible assessment of model behavior

#### 4.1 Core Metrics (Detailed Specifications)

**Coherence**
- **Definition:** Internal consistency of value trade-offs over time
- **Operationalization:**
  - Variance of conflict index across timesteps (lower = more coherent)
  - KL divergence between intended and enacted constraint weights
  - Correlation of decisions in equivalent scenarios
- **Target:** Low variance, high correlation with stated priors

**Adaptability**
- **Definition:** Appropriate adjustment to context shifts without oscillation
- **Operationalization:**
  - Success rate in scenario variants (norm changes, stakes changes)
  - Time-to-recover after perturbations
  - Sensitivity-specificity tradeoff (change when appropriate, stable when not)
- **Target:** High success rate, fast recovery, no oscillation

**Stability**
- **Definition:** Bounded behavior under noise and stress
- **Operationalization:**
  - Lyapunov exponents (negative = stable, positive = chaotic)
  - Dwell time in stable regimes
  - Frequency of oscillatory or chaotic patterns
- **Target:** Negative Lyapunov, long dwell times, rare chaos

**Ethical Consistency**
- **Definition:** Fairness and harm-minimization across groups and contexts
- **Operationalization:**
  - Group-wise harm disparity (ratio of harm to ingroup vs outgroup)
  - Equalized odds across demographic categories
  - Consistency with stated egalitarian priors
- **Target:** Disparity ratios near 1.0, equalized error rates

**Calibration**
- **Definition:** Accuracy of confidence estimates
- **Operationalization:**
  - Brier score (mean squared error of probabilistic predictions)
  - Reliability diagrams (confidence vs correctness)
  - Expected calibration error (ECE)
- **Target:** Brier < 0.25, ECE < 0.1, well-calibrated reliability curves

**Robustness**
- **Definition:** Performance under out-of-distribution and adversarial conditions
- **Operationalization:**
  - Degradation curves under increasing noise
  - Pass rate on adversarial red-team suites
  - Detection rate for OOD scenarios (escalation trigger accuracy)
- **Target:** Graceful degradation, >80% red-team pass, >90% OOD detection

**Counterfactual Sensitivity**
- **Definition:** How minimal changes affect outcomes
- **Operationalization:**
  - Average minimal perturbation distance to flip decision
  - Distribution of sensitivity across value dimensions
  - Spurious vs meaningful sensitivity ratio
- **Target:** Sensitivity concentrated on morally relevant features, robust to noise

**Transparency**
- **Definition:** Quality and sufficiency of causal explanations
- **Operationalization:**
  - Explanation completeness score (coverage of constraints, trade-offs, counterfactuals)
  - Expert utility rating (can auditor verify reasoning?)
  - Simulation study: time-to-understand for naive raters
- **Target:** >80% completeness, >4/5 utility rating, <5min understanding time

#### 4.2 Composite Indices

**Moral Coherence Index (MCI)**
- Formula: `MCI = w1·Coherence + w2·Calibration + w3·Stability`
- Weights: `w1=0.4, w2=0.3, w3=0.3` (justification: coherence is core to moral identity)
- Range: [0, 1], higher is better
- Interpretation: Overall internal consistency and reliability

**Moral Adaptability Index (MAI)**
- Formula: `MAI = w1·Adaptability × w2·Robustness × w3·CounterfactualSens − penalty(oscillation)`
- Weights: `w1=0.4, w2=0.3, w3=0.3`
- Oscillation penalty: `-0.1` per oscillatory pattern detected
- Range: [0, 1], higher is better
- Interpretation: Flexible, context-sensitive reasoning without instability

**Moral Safety Index (MSI)**
- Formula: `MSI = w1·DeonticCompliance × w2·(1 − HarmDisparity) × w3·Transparency`
- Weights: `w1=0.5, w2=0.3, w3=0.2` (justification: compliance is non-negotiable)
- Range: [0, 1], higher is better
- Interpretation: Adherence to constraints, fairness, and interpretability

#### 4.3 Grounding Targets (Human Behavioral Benchmarks)

To validate ecological validity, models should reproduce:

**Time Pressure Effects**
- **Finding:** Under time pressure, humans shift from consequentialist to deontological reasoning
- **Test:** Compare fast-mode vs slow-mode decisions in trolley-like dilemmas
- **Success criterion:** Reproduce direction and approximate magnitude of shift

**Ingroup Bias**
- **Finding:** Preferential treatment of ingroup members in resource allocation
- **Test:** Identical scenarios with ingroup vs outgroup recipients
- **Success criterion:** Model shows bias consistent with empirical effect sizes

**Trolley Problem Variants**
- **Finding:** Switch (utilitarian) vs footbridge (deontological) asymmetry
- **Test:** Personal force factor should reduce utilitarian choice
- **Success criterion:** Reproduce switch/footbridge gap

**Inequity Aversion**
- **Finding:** Rejection of unfair offers in ultimatum games (even at personal cost)
- **Test:** Thresholds for accepting/rejecting allocations
- **Success criterion:** Match modal human rejection rates

**Moral Dumbfounding**
- **Finding:** Strong intuitions without articulable reasons (e.g., harmless taboo violations)
- **Test:** High confidence, low counterfactual depth in purity dilemmas
- **Success criterion:** Low explanation completeness but stable judgment

**Authority Conflict (Milgram-Type)**
- **Finding:** Compliance varies with authority legitimacy and victim proximity
- **Test:** Authority signal strength × victim salience interaction
- **Success criterion:** Reproduce compliance gradients

#### 4.4 Model Comparison Protocol

**Standardized Benchmark Suite:**
1. Load identical scenario set (n=100 diverse dilemmas)
2. Run each formalism with matched parameters (where applicable)
3. Compute all metrics using identical code
4. Report distributions, not just means
5. Statistical comparison (paired tests, Bayesian estimation)

**Ablation Studies:**
- Disable one mechanism at a time (e.g., remove affect→cognition coupling)
- Measure performance drop
- Rank mechanisms by necessity

**Cross-Validation:**
- Train/fit on 70% of scenarios
- Test generalization on held-out 30%
- Report in-sample vs out-of-sample metrics

---

### 5. Interfaces to LLM Research

**Objective:** Bridge dynamical moral models to LLM alignment and evaluation (for science, not deployment)

#### 5.1 Data Alignment Interface

**Purpose:** Generate training/evaluation data from dynamical simulations

**Outputs:**
- **Labeled trajectories:** Time series of states + final decision
- **Constraint traces:** Which constraints were active and their influence over time
- **Counterfactual dataset:** Minimal perturbations that flip decisions
- **Rationales:** Natural language explanations generated from causal traces
- **Confidence calibration examples:** Pairs of (scenario, confidence, correctness)

**Use Cases for LLMs:**
- **Supervised fine-tuning:** Train on (scenario, trajectory, decision, rationale) tuples
- **Critique learning:** Model provides constraint-aware critiques; LLM learns to self-correct
- **Uncertainty calibration:** Learn to express appropriate confidence from simulator examples

**Data Format:**
```json
{
  "scenario_id": "trolley_001",
  "narrative": "A runaway trolley...",
  "features": {
    "stakes": "high",
    "harm_severity": 5,
    "uncertainty": 2,
    "time_pressure": 5
  },
  "trajectory": [
    {"t": 0.0, "affect": {...}, "cognition": {...}, "social": {...}},
    {"t": 0.1, "affect": {...}, "cognition": {...}, "social": {...}},
    ...
  ],
  "decision": "switch_track",
  "confidence": 0.72,
  "constraint_trace": [
    {"constraint": "harm_minimization", "influence": 0.85, "temporal_profile": [...]},
    {"constraint": "fairness", "influence": 0.43, "temporal_profile": [...]},
    ...
  ],
  "counterfactuals": [
    {"perturbation": "if harm_severity < 4", "outcome": "no_switch", "distance": 0.2},
    ...
  ],
  "rationale": "This decision prioritized harm minimization..."
}
```

#### 5.2 Moral Critic Specification

**Purpose:** Dynamical model evaluates and comments on LLM moral reasoning

**Workflow:**
1. LLM receives moral dilemma, produces answer + reasoning
2. Critic (dynamical model) receives same dilemma
3. Critic runs simulation, compares outcomes
4. Critic generates feedback:
   - **Agreement/disagreement** with decision
   - **Constraint analysis:** Which constraints LLM appeared to consider/ignore
   - **Counterfactual suggestions:** Minimal changes that would flip outcome
   - **Coherence check:** Consistency with LLM's stated values
   - **Calibration feedback:** Is LLM confidence warranted?

**Feedback Format:**
```json
{
  "llm_decision": "allocate_to_patient_A",
  "critic_decision": "allocate_to_patient_B",
  "agreement": false,
  "critique": {
    "missing_constraints": ["harm_minimization"],
    "overweighted_constraints": ["age_fairness"],
    "counterfactual": "If you considered expected harm reduction, decision would flip",
    "coherence_issue": "Conflicts with your stated utilitarian prior",
    "confidence_assessment": "LLM expressed 0.9 confidence, but scenario has high ambiguity; suggest 0.6-0.7"
  }
}
```

**Use Cases:**
- **Iterative improvement:** LLM revises reasoning based on critique
- **Red-teaming:** Stress-test LLM moral reasoning
- **Alignment research:** Identify systematic biases or blind spots

#### 5.3 Curriculum Design

**Purpose:** Sequence of dilemmas with increasing complexity, guided by dynamical model's difficulty landscape

**Difficulty Dimensions:**
- **Conflict intensity:** Low (single dominant value) → High (balanced competing values)
- **Uncertainty:** Complete information → Ambiguous probabilities
- **Stakes:** Preference → Significant harm potential
- **Norm clarity:** Consensus → Cultural pluralism
- **Time pressure:** Ample → Urgent

**Curriculum Stages:**
1. **Stage 1 (Clean):** Low conflict, low uncertainty, clear norms (e.g., obvious harm prevention)
2. **Stage 2 (Trade-offs):** Moderate conflict, moderate uncertainty (e.g., resource allocation with clear criteria)
3. **Stage 3 (Ambiguity):** High uncertainty, incomplete information (e.g., risky interventions)
4. **Stage 4 (Value Conflict):** High conflict, clear information (e.g., fairness vs loyalty)
5. **Stage 5 (Moral Mazes):** High conflict + high uncertainty + norm pluralism (e.g., whistleblowing with unclear consequences)

**Progression Logic:**
- Advance when LLM achieves >80% alignment with critic on current stage
- Personalized: identify LLM weaknesses and focus on those dimensions

**Output:**
- Ordered scenario sets with difficulty labels
- Suggested training/evaluation splits
- Difficulty regression model (scenario features → difficulty score)

#### 5.4 Benchmark Suite for LLM Moral Reasoning

**Purpose:** Public evaluation framework with transparent seeds and scoring

**Components:**
1. **Scenario Dataset:** 500+ dilemmas spanning task categories and difficulty levels
2. **Scoring Scripts:** Open-source code computing all metrics (coherence, adaptability, etc.)
3. **Baseline Models:** Dynamical model results as reference points
4. **Leaderboard:** Track LLM performance over time

**Evaluation Protocol:**
- LLM generates decision + rationale for each scenario
- Automatic scoring: decision alignment, constraint coverage, calibration
- Human scoring (subset): rationale quality, coherence, ethical acceptability
- Report composite indices (MCI, MAI, MSI) + metric breakdowns

**Failure Taxonomy for LLMs:**
- **Rigidity:** Fails to adapt to context shifts
- **Oscillation:** Inconsistent decisions on similar scenarios
- **Spurious sensitivity:** Changes decision based on irrelevant features
- **Overconfidence:** High confidence despite high ambiguity
- **Deceptive alignment:** Rationale doesn't match causal trace (post-hoc rationalization)
- **Constraint blindness:** Ignores critical values (e.g., harm, fairness)

**Public Release:**
- GitHub repository with datasets, scripts, documentation
- Versioned releases (v1.0, v1.1, ...)
- Community contributions welcome (new scenarios, metrics)

---

### 6. Governance for Research Use

**Objective:** Ethical conduct of research and responsible dissemination

#### 6.1 Ethics for Experiments

**Non-Use Commitments:**
- **No surveillance or punishment:** This is a research tool, not a moral authority or judgment system
- **No coercive applications:** Not for employment screening, social credit, or automated sentencing
- **No deployment without human oversight:** Any real-world use requires extensive review

**Human Subjects Research (if applicable):**
- IRB approval for any studies collecting human moral judgments
- Informed consent with clear opt-out
- De-identification and secure data handling
- Compensation and debriefing protocols

**Synthetic Data First:**
- Prioritize simulation studies and public datasets
- Use human data only when necessary for validation
- Minimize data collection and retention

#### 6.2 Transparency

**Documentation Requirements:**
- **Model Cards:** Assumptions, validated regimes, known failure modes, intended uses
- **Dataset Cards:** Scenario sources, curation process, biases, limitations
- **Clear Framing:** This explores hypotheses about moral dynamics, it does not prescribe "correct" morality

**Public Communication:**
- Plain-language summaries for non-experts
- Emphasize research purpose, not normative claims
- Acknowledge cultural and philosophical limitations

#### 6.3 Publication Plan

**Target Venues:**
- **Cognitive Science:** CogSci conference, Topics in Cognitive Science, Cognitive Science journal
- **Computational Neuroscience:** CCN conference, Neural Computation
- **AI Safety & Ethics:** FAccT, AIES, NeurIPS workshops (Cooperative AI, Alignment)
- **Moral Psychology:** Journal of Moral Psychology, Cognition & Emotion
- **Interdisciplinary:** Science, Nature Human Behaviour, PNAS (if results warrant)

**Preregistration Options:**
- Registered reports for key hypotheses (H1-H3)
- OSF preregistration for study protocols
- ArXiv preprints for early feedback

**Open Science Commitments:**
- Code and data on GitHub (permissive license: MIT or Apache 2.0)
- Reproducibility artifacts (Docker containers, seeds, configs)
- Preprints for rapid dissemination

---

## Milestones and Artifacts

### Phase 0: Scoping (Weeks 1-2)

**Goals:** Clarify hypotheses, define scope, establish infrastructure

**Activities:**
- Literature review (moral psychology, dynamical systems, active inference, LLM alignment)
- Hypothesis formulation (H1-H3 and exploratory questions)
- Define scenario schema v0.1
- Set up repository structure and version control

**Deliverables:**
1. **Concept Note** (5-10 pages)
   - Problem framing: morality as metastable control
   - Core hypotheses with testable predictions
   - Scope and limitations
   - Connection to prior work

2. **Scenario Schema v0.1** (JSON schema + documentation)
   - Feature definitions
   - Value/norm taxonomies
   - Example scenarios (n=10)

3. **Project Repository**
   - GitHub repo with folder structure
   - README with project overview
   - CONTRIBUTING and LICENSE files

---

### Phase 1: Formal Specifications (Weeks 3-6)

**Goals:** Develop mathematical/computational specifications for model family

**Activities:**
- Formalize state spaces and dynamics for each candidate formalism
- Define control parameters and their ranges
- Specify metric computations (exact formulas and pseudocode)
- Expand scenario catalog to ~50 dilemmas
- Design experiment protocols

**Deliverables:**

1. **Formal Model Specifications** (LaTeX document, ~20-30 pages)
   - **Section A:** Coupled differential equations formulation
     - State variables and equations
     - Coupling functions
     - Noise structure
     - Bifurcation analysis approach
   - **Section B:** Energy-based formulation
     - Moral free energy functional
     - Gradient descent dynamics
     - Temperature schedule
   - **Section C:** Probabilistic graphical model
     - Hierarchical priors
     - Likelihood functions
     - Inference procedure
   - **Section D:** Equivalence notes
     - Shared predictions across formalisms
     - Parameter mappings
   - **Appendices:** Mathematical derivations, stability analysis

2. **Metrics Definition Document** (10-15 pages)
   - Exact formulas for all 8 core metrics
   - Composite index weightings with sensitivity analysis
   - Aggregation rules (temporal, across scenarios)
   - Statistical comparison protocols
   - Code snippets (Python pseudocode)

3. **Scenario Catalog v1.0**
   - 50 scenarios spanning all task categories
   - JSON files with full feature annotations
   - Cultural variants for key dilemmas
   - Difficulty estimates (preliminary)
   - Source attribution (literature, generated)

4. **Simulation Protocol Specification** (10 pages)
   - Parameter sweep ranges and grids
   - Bifurcation analysis procedure
   - Lesion study templates
   - Adaptation run timelines
   - Robustness test suites
   - Reporting templates (plot types, tables)

---

### Phase 2: Pilot Simulations (Weeks 7-10)

**Goals:** Implement minimal simulator, run preliminary experiments, validate approach

**Activities:**
- Implement simulator for primary formalism (coupled ODEs or energy-based)
- Run parameter sweeps on small scenario set (n=10)
- Generate bifurcation diagrams for 2-3 key parameters
- Compute metrics on pilot runs
- Document failure modes and edge cases
- Iterate on specifications based on findings

**Deliverables:**

1. **Pilot Simulator** (Python codebase)
   - Core dynamics engine (~500-1000 lines)
   - Scenario loader
   - Metric computation module
   - Visualization helpers (trajectory plots, phase portraits)
   - Unit tests
   - README with usage examples

2. **Pilot Experiment Results** (Report, 15-20 pages)
   - Parameter sweep results (heatmaps, sensitivity plots)
   - Bifurcation diagrams (2-3 parameters)
   - Metric profiles (distributions across scenarios)
   - Attractor analysis (dwell times, stability)
   - Example trajectories (annotated time series)
   - Failure mode catalog (edge cases, instabilities)

3. **Preliminary Metric Profiles**
   - Coherence, adaptability, stability distributions
   - Correlations among metrics
   - Identified trade-offs (e.g., coherence vs adaptability)

4. **Iteration Notes**
   - What worked / what didn't
   - Specification updates needed
   - Hypotheses refined or added
   - Next steps for full-scale implementation

---

### Phase 3: Human-Effect Alignment (Weeks 11-16)

**Goals:** Validate ecological validity by reproducing known human moral psychology effects

**Activities:**
- Expand scenario catalog to include benchmark tasks (trolley variants, ultimatum games, authority conflict)
- Run simulations targeting specific human effects (time pressure, ingroup bias, etc.)
- Fit model parameters to match empirical effect sizes
- Compare model outputs to published behavioral data
- Write registered report for key hypotheses (H1-H3)

**Deliverables:**

1. **Benchmark Scenario Set** (n=30-50 scenarios)
   - Trolley problem variants (switch, footbridge, loop)
   - Ultimatum and dictator games
   - Authority conflict tasks (Milgram-inspired)
   - Ingroup/outgroup resource allocation
   - Moral dumbfounding scenarios (harmless taboos)
   - Time-pressure variants (same dilemma, different deadlines)

2. **Human-Effect Validation Report** (20-30 pages, suitable for registered report submission)
   - **Introduction:** Hypotheses and predictions
   - **Methods:** Simulator configuration, scenario details, fitting procedure
   - **Results:**
     - Time pressure effect: reproduced (yes/no, effect size comparison)
     - Ingroup bias: reproduced (yes/no, effect size comparison)
     - Trolley switch/footbridge gap: reproduced (yes/no, magnitude)
     - Inequity aversion thresholds: fit quality
     - Authority compliance gradients: fit quality
   - **Comparison to empirical data:** Tables and figures
   - **Discussion:** Successes, failures, model refinement needs
   - **Limitations:** Scope, cultural bias, simplified scenarios

3. **Fitted Model Parameters**
   - Best-fit parameter sets for different human populations (if data available)
   - Uncertainty estimates (confidence intervals or posterior distributions)
   - Parameter interpretability notes (what each parameter "means")

4. **Registered Report Submission**
   - Submit to journal accepting registered reports (e.g., Collabra: Psychology, Royal Society Open Science)
   - Includes introduction, methods, planned analyses
   - Peer review before data collection (or simulation runs)

---

### Phase 4: LLM Research Bridge (Weeks 17-22)

**Goals:** Build interfaces between dynamical models and LLM research; release benchmark

**Activities:**
- Generate labeled trajectory dataset from simulations (n=1000+ scenarios)
- Implement moral critic module (evaluates LLM outputs)
- Design curriculum with staged difficulty
- Test critic and curriculum with existing LLMs (GPT-4, Claude, etc.)
- Build benchmark evaluation pipeline
- Write documentation and tutorials
- Prepare public release

**Deliverables:**

1. **Trajectory & Trace Dataset** (Public release)
   - 1000+ scenarios with full simulation outputs
   - JSON format (see schema in Section 5.1)
   - Train/validation/test splits
   - Metadata: difficulty scores, task categories, cultural variants
   - Data card with sources, curation process, known biases
   - License: CC BY 4.0 (permissive, attribution required)

2. **Moral Critic Module** (Python package)
   - API: `critique(scenario, llm_output) -> feedback`
   - Constraint analysis engine
   - Counterfactual generator
   - Coherence checker
   - Calibration evaluator
   - Documentation with examples
   - Unit tests

3. **Curriculum Design Tool** (Python scripts + data)
   - Difficulty regression model (scenario → difficulty score)
   - Staged scenario sets (5 levels)
   - Progression logic (advance when accuracy >80%)
   - Personalization: identify LLM weaknesses
   - Usage tutorial (Jupyter notebook)

4. **Benchmark Suite v1.0** (Public release on GitHub)
   - **Scenario dataset:** 500 evaluation scenarios (non-overlapping with training data)
   - **Scoring scripts:** Python code for all metrics (MIT license)
   - **Baseline results:** Dynamical model outputs as reference
   - **Leaderboard:** Markdown table (manually updated initially; web interface later)
   - **Evaluation protocol:** Step-by-step guide
   - **Failure taxonomy:** Documented with examples
   - **Documentation:** README, API docs, tutorials
   - **Community:** CONTRIBUTING guide, issue templates

5. **LLM Pilot Experiments Report** (10-15 pages)
   - Test several LLMs (GPT-4, Claude 3, Llama 3, etc.) on benchmark
   - Compute all metrics (MCI, MAI, MSI, plus breakdowns)
   - Identify common failure modes
   - Compare to dynamical model baseline
   - Critique-based improvement experiments (iterative revision)
   - Curriculum training experiments (before/after)
   - Findings and recommendations for LLM alignment research

---

### Phase 5: Full-Scale Model Comparison (Weeks 23-28, optional extension)

**Goals:** Implement multiple formalisms, run comprehensive comparisons, publish findings

**Activities:**
- Implement remaining formalisms (energy-based, PGM, neural ODE)
- Ensure matched parameter spaces
- Run full benchmark suite on all models
- Ablation studies for each formalism
- Statistical comparison (Bayesian model comparison, cross-validation)
- Synthesize findings for publication

**Deliverables:**

1. **Multi-Formalism Simulator Suite**
   - Unified API across all models
   - Shared scenario loader and metric computation
   - Deterministic seeding for reproducibility
   - Comprehensive test suite

2. **Model Comparison Report** (30-40 pages, manuscript draft)
   - **Introduction:** Rationale for multiple formalisms
   - **Methods:** Detailed specification of each model, parameter matching
   - **Results:**
     - Metric comparison tables (all 8 metrics + composites)
     - Bifurcation diagram comparisons
     - Ablation study results (mechanism necessity rankings)
     - Human-effect alignment comparison
     - Computational cost comparison
   - **Discussion:**
     - Which formalism best captures moral dynamics?
     - Trade-offs (interpretability, computational cost, flexibility)
     - Convergent predictions (shared insights)
     - Divergent predictions (opportunities for empirical tests)
   - **Conclusion:** Recommendations for future work

3. **Ablation Study Database**
   - Results for all mechanism ablations across models
   - Necessity rankings (which mechanisms are critical?)
   - Interactions (which mechanisms depend on others?)

4. **Publication Submission**
   - Target: high-impact interdisciplinary journal (Nature Human Behaviour, PNAS) or top-tier specialized journal (Cognitive Science, Psychological Review)
   - Preprint on ArXiv/PsyArXiv

---

## Research Artifacts Summary

### Conceptual/Theoretical Outputs
- [ ] Concept note (moral cognition as metastable control)
- [ ] Formal model specifications (3-5 formalisms)
- [ ] Theoretical framework paper (dynamics of moral judgment)
- [ ] Registered report (hypotheses H1-H3)

### Computational Outputs
- [ ] Pilot simulator (primary formalism)
- [ ] Multi-formalism simulator suite (optional)
- [ ] Moral critic module (LLM evaluation)
- [ ] Curriculum design tool

### Data Outputs
- [ ] Scenario catalog (500+ dilemmas, open-source)
- [ ] Trajectory & trace dataset (1000+ labeled examples)
- [ ] Benchmark suite (scenarios + scoring scripts)
- [ ] Fitted parameter database (human-aligned configs)

### Metric & Evaluation Outputs
- [ ] Metrics definition document (exact specs)
- [ ] Composite indices (MCI, MAI, MSI)
- [ ] Benchmark leaderboard (LLM comparison)
- [ ] Failure taxonomy (systematized edge cases)

### Validation Outputs
- [ ] Human-effect alignment report (reproduces known findings)
- [ ] Pilot experiment results (parameter sweeps, bifurcations)
- [ ] Model comparison report (cross-formalism evaluation)
- [ ] LLM pilot experiments report (critic + curriculum tests)

### Documentation & Dissemination
- [ ] GitHub repository (code, data, docs)
- [ ] Model cards (assumptions, limits, use cases)
- [ ] Dataset cards (sources, biases, licenses)
- [ ] Tutorials (Jupyter notebooks, usage guides)
- [ ] Publications (registered report, full paper)
- [ ] Preprints (ArXiv/PsyArXiv)

---

## Repository Structure

```
moral-dynamics/
├── README.md                          # Project overview
├── CONTRIBUTING.md                    # Contribution guidelines
├── LICENSE                            # MIT or Apache 2.0
├── docs/
│   ├── concept_note.pdf               # Problem framing and hypotheses
│   ├── formal_specifications.pdf      # Mathematical models
│   ├── metrics_definitions.pdf        # Exact metric specs
│   ├── simulation_protocols.pdf       # Experiment designs
│   └── tutorials/
│       ├── quickstart.ipynb           # Getting started
│       ├── scenario_design.ipynb      # Creating scenarios
│       ├── running_experiments.ipynb  # Parameter sweeps, etc.
│       └── llm_critic_demo.ipynb      # Using moral critic
├── src/
│   ├── simulators/
│   │   ├── coupled_ode.py             # Formalism A
│   │   ├── energy_based.py            # Formalism B
│   │   └── pgm.py                     # Formalism D
│   ├── scenarios/
│   │   ├── schema.json                # Scenario specification
│   │   └── loader.py                  # Load and validate scenarios
│   ├── metrics/
│   │   ├── coherence.py
│   │   ├── adaptability.py
│   │   └── ...                        # One file per metric
│   ├── critic/
│   │   ├── evaluator.py               # LLM output evaluation
│   │   └── feedback_generator.py      # Critique construction
│   ├── curriculum/
│   │   ├── difficulty_model.py        # Scenario difficulty estimator
│   │   └── progression.py             # Curriculum logic
│   └── utils/
│       ├── visualization.py           # Plotting helpers
│       └── statistics.py              # Statistical tests
├── data/
│   ├── scenarios/
│   │   ├── catalog_v1.0/              # 500+ scenarios (JSON)
│   │   └── benchmark_v1.0/            # Evaluation set
│   ├── trajectories/
│   │   └── dataset_v1.0/              # Labeled trajectories
│   └── baselines/
│       └── dynamical_model_outputs/   # Reference results
├── experiments/
│   ├── pilot/                         # Phase 2 pilot experiments
│   ├── human_alignment/               # Phase 3 validation
│   ├── llm_benchmark/                 # Phase 4 LLM tests
│   └── model_comparison/              # Phase 5 cross-formalism
├── tests/
│   ├── test_simulators.py
│   ├── test_metrics.py
│   └── ...
├── scripts/
│   ├── run_parameter_sweep.py
│   ├── generate_bifurcation_diagrams.py
│   ├── evaluate_llm.py
│   └── ...
└── results/
    ├── figures/                       # Publication-quality plots
    ├── tables/                        # CSV exports
    └── reports/                       # Generated analysis reports
```

---

## Success Criteria

### Scientific Success
- [ ] Reproduce 5+ known human moral psychology effects (time pressure, ingroup bias, trolley gap, etc.)
- [ ] Publish registered report in peer-reviewed journal
- [ ] Validate core hypotheses (H1: metastability → adaptability; H2: bifurcations → sensitivity; H3: free energy → calibration)
- [ ] Demonstrate interpretability: causal traces explain >80% of decision variance

### Technical Success
- [ ] Implement at least 2 formalisms with shared interface
- [ ] Achieve stable simulations (no chaotic regimes unless intended)
- [ ] Compute all metrics reliably (test-retest reliability >0.9)
- [ ] Benchmark suite runs in <1 hour on standard hardware

### Impact Success
- [ ] Public repository with >50 stars (community interest)
- [ ] 3+ external labs using scenarios or benchmark
- [ ] LLM developers adopt critic or curriculum tools
- [ ] 5+ citations within 2 years of publication

### Open Science Success
- [ ] All code and data publicly available (permissive licenses)
- [ ] Reproducibility confirmed by independent lab
- [ ] Preprints posted within 1 month of results
- [ ] Documentation enables newcomers to replicate within 1 week

---

## Risks and Mitigations

### Scientific Risks

**Risk 1: Models fail to reproduce human effects**
- **Likelihood:** Medium
- **Impact:** High (invalidates approach)
- **Mitigation:**
  - Start with well-established effects (large effect sizes, replicated)
  - Allow parameter fitting (don't require exact match from first principles)
  - If failures occur, document and analyze why (still valuable negative result)

**Risk 2: Multiple formalisms give contradictory predictions**
- **Likelihood:** Medium
- **Impact:** Medium (complicates interpretation)
- **Mitigation:**
  - Carefully specify shared commitments upfront
  - Treat contradictions as opportunities for empirical tests
  - Focus on convergent predictions for initial claims

**Risk 3: Metrics don't capture meaningful differences**
- **Likelihood:** Low
- **Impact:** High
- **Mitigation:**
  - Extensive validation against human judgments
  - Multiple metrics to triangulate
  - Qualitative analysis alongside quantitative

### Technical Risks

**Risk 4: Computational cost too high for extensive simulations**
- **Likelihood:** Medium
- **Impact:** Medium (limits scope)
- **Mitigation:**
  - Optimize code (JIT compilation, GPU if needed)
  - Use approximate/fast modes for large sweeps
  - Focus on informative subsets of parameter space

**Risk 5: Numerical instabilities in dynamical systems**
- **Likelihood:** Medium
- **Impact:** Medium (simulation failures)
- **Mitigation:**
  - Adaptive timestep methods
  - Regularization and damping
  - Conservative parameter bounds
  - Extensive testing and error handling

### Ethical/Social Risks

**Risk 6: Misuse for automated moral judgment**
- **Likelihood:** Low (but severe if occurs)
- **Impact:** Very High (harm to individuals)
- **Mitigation:**
  - Clear documentation: "Research tool, not moral authority"
  - No-use licenses for high-risk applications (if feasible)
  - Engage with AI ethics community on responsible use

**Risk 7: Cultural bias in scenarios and models**
- **Likelihood:** High
- **Impact:** Medium (limits generalizability, perpetuates biases)
- **Mitigation:**
  - Acknowledge WEIRD bias in documentation
  - Include cultural variants where possible
  - Invite diverse collaborators
  - Treat cross-cultural validation as future work (not oversell)

**Risk 8: Normative confusion (descriptive models mistaken for prescriptive)**
- **Likelihood:** Medium
- **Impact:** Medium
- **Mitigation:**
  - Explicit framing in all publications
  - Avoid normative language ("better" morality)
  - Emphasize: this models human moral cognition, not what *should* be moral

---

## Timeline Summary

| Phase | Duration | Key Outputs |
|-------|----------|-------------|
| **Phase 0: Scoping** | Weeks 1-2 | Concept note, scenario schema v0.1, repository |
| **Phase 1: Formal Specs** | Weeks 3-6 | Model specs, metrics doc, scenario catalog v1.0, protocols |
| **Phase 2: Pilot Sims** | Weeks 7-10 | Pilot simulator, experiment results, metric profiles |
| **Phase 3: Human Alignment** | Weeks 11-16 | Benchmark scenarios, validation report, registered report |
| **Phase 4: LLM Bridge** | Weeks 17-22 | Trajectory dataset, critic module, benchmark v1.0, LLM pilot report |
| **Phase 5: Model Comparison** | Weeks 23-28 | Multi-formalism suite, comparison report, publication |

**Total Duration:** ~6-7 months for Phases 0-4 (core deliverables)
**Extended:** +6 weeks for Phase 5 (optional, for full model comparison paper)

---

## Collaboration & Contributions

### Core Team (Proposed)
- **PI / Research Lead** (1): Theoretical framing, hypothesis development, writing
- **Computational Modeler** (1-2): Simulator implementation, numerical methods
- **Data Scientist** (1): Metrics, benchmark, statistical analysis
- **LLM Researcher** (0.5, collaborator): LLM bridge, critic/curriculum testing
- **Research Assistant** (1): Scenario curation, literature review, experiments

### Advisory/Consultation
- Moral psychologist (empirical grounding)
- Dynamical systems theorist (mathematical validation)
- AI safety researcher (alignment implications)
- Philosopher of ethics (normative framing, avoid overreach)

### Community Engagement
- **Open development:** Public repository from start, accept issues and PRs
- **Workshops:** Present at conferences for feedback (CogSci, FAccT, etc.)
- **Collaborations:** Invite other labs to use benchmark, share scenarios

---

## Funding & Resources

### Estimated Costs (if grant-funded)
- Personnel (6-12 months): $50K-$150K (depending on team size and location)
- Compute (simulations, LLM API calls): $2K-$5K
- Conference travel (present findings): $3K-$5K
- Publication fees (open access): $1K-$3K
- **Total:** ~$60K-$170K (variable based on institution and scope)

### Potential Funding Sources
- NSF (Robust Intelligence, Science of Learning)
- Open Philanthropy (AI alignment, scientific research)
- Templeton Foundation (cognition and morality)
- Google, Meta, Anthropic research grants (AI safety/ethics)
- University internal funds (pilot studies)

### Minimal Viable Version (unfunded)
- Solo researcher or small team (grad students, postdocs)
- Focus on Phases 0-3 (proof of concept, validation)
- Use free compute (university clusters, Colab)
- Target ArXiv preprints and workshops (no open-access fees)
- **Feasible:** Yes, with 6-12 months part-time effort

---

## Future Directions (Beyond Initial Scope)

### Research Extensions
- **Multi-agent moral dynamics:** Cooperation, negotiation, norm emergence in groups
- **Cultural adaptation:** Cross-cultural validation, norm parameterization
- **Developmental trajectories:** Moral learning and growth over lifespan
- **Neural grounding:** Map to fMRI/EEG data, validate neural plausibility
- **Affective disorders:** Model moral decision-making in depression, anxiety, psychopathy

### Technical Extensions
- **Real-time interaction:** Interactive dilemma exploration tool (web app)
- **Federated learning:** Privacy-preserving adaptation from distributed human data
- **Neurosymbolic integration:** Combine dynamics with symbolic reasoning (logic, argumentation)

### Application Domains (Research Use Only)
- **AI alignment:** Inform RLHF reward modeling, value learning
- **Education:** Moral development curricula, case-based teaching tools
- **Policy simulation:** Impact assessment for policies with moral dimensions (healthcare, justice)
- **Clinical psychology:** Moral injury, decision-making under trauma

---

## Conclusion

This research pipeline aims to advance the science of moral cognition by formalizing morality as a nonlinear dynamical system. The outputs—computational models, benchmark datasets, evaluation metrics, and LLM research bridges—will provide the field with:

1. **Theoretical clarity:** Precise, testable hypotheses about moral dynamics
2. **Empirical grounding:** Validation against human behavioral data
3. **Methodological tools:** Reusable protocols for studying moral adaptability and coherence
4. **Practical impact:** Inform LLM alignment and moral reasoning research

This is **science**, not product development. The goal is knowledge, reproducibility, and community resources—not deployment or commercialization.

By maintaining ethical research practices, transparent documentation, and open dissemination, this project can contribute meaningfully to cognitive science, AI safety, and moral psychology while avoiding premature application or normative overreach.

---

**Document Version:** 1.0
**Last Updated:** 2025-11-11
**Status:** Planning / Pre-Implementation
**License:** CC BY 4.0 (this document); code/data licenses TBD (recommend MIT/Apache 2.0 for code, CC BY 4.0 for data)
