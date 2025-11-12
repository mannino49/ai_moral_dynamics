# Computational Modeling & Technical Documentation

Below is a comprehensive blueprint for the modeling layer. It's organized around five deliverables: model architecture, simulation protocols, algorithmic specification (descriptive only), data schema, and API/integration.

## 1) Model Architecture Blueprint

### 1.1 Purpose
Represent moral cognition as a nonlinear dynamical system where moral judgments emerge from interactions among affective, cognitive, and social subsystems under uncertainty and time pressure.

### 1.2 Core State Space
- **Affective subsystem:** valence, arousal, empathy/compassion, anger/aversiveness.
- **Cognitive subsystem:** rule adherence/deontic pressure, outcome valuation/utility, uncertainty/ambiguity, counterfactual depth (capacity to evaluate alternatives), working memory load.
- **Social subsystem:** perceived norm pressure, reputation risk, reciprocity/kinship weighting, authority/role constraints, identity/ingroup-outgroup salience.
- **Context/memory modulators:** recent outcomes, narrative frames, moral identity commitment, long-term priors about fairness/harm.

Each state is continuous and evolves over time; the vector of states x(t) lives in a coupled, noisy dynamical system.

### 1.3 Control Parameters (Tunable "Knobs")
- Temperature/exploration: stochasticity in state updates and choice.
- Coupling strengths: affect→cognition (e.g., empathy shaping utility), social→cognition (norms biasing rule application), cognition→affect (reappraisal).
- Salience gains: attention weights for harm, fairness, loyalty, authority, purity (or alternate value taxonomies).
- Constraint weights: time pressure, stakes, epistemic uncertainty, moral injury risk.
- Learning rates: how quickly priors and couplings adapt from feedback.
- Regularizers: stability vs flexibility trade-off; "moral free energy" penalty for incoherence.

### 1.4 Dynamics (Conceptual Form)
- Continuous-time evolution via coupled differential equations with nonlinear transfer functions and noise.
- Attractors correspond to provisional moral orientations (e.g., care-first, fairness-first, loyalty-first, rule-first).
- Metastability supports rapid reconfiguration when context changes; bifurcations mark moral conflict/crisis points.
- Decision formation integrates a bounded-evidence process (accumulating support for options) coupled to the state dynamics.

### 1.5 Mechanisms for Adaptation
- Predictive processing loop: minimize expected "moral free energy" (conflict + prediction error + norm violation cost).
- Reinforcement/constraint learning: adjust couplings and priors from outcome feedback, peer approval, and self-consistency signals.
- Context gating: scenario features up/down-regulate subsystem gains (e.g., high stakes increase deontic pressure).

### 1.6 Outputs
- Action choice(s) with confidence and latency.
- Trajectories through state space (time series).
- Explanations: which constraints dominated; causal path summary.
- Metrics: moral coherence, adaptability, stability, regret risk, fairness consistency, norm compliance, robustness.

## 2) Simulation Protocols

### 2.1 Experiment Types
- Parameter sweeps: vary coupling strengths, temperature, and salience gains to map regimes of stability vs adaptability.
- Bifurcation analysis: identify thresholds where small context shifts flip decisions.
- Lesion/ablation studies: dampen a subsystem (e.g., empathy) to examine moral impairment patterns.
- Time-pressure manipulations: compare outcomes under different decision deadlines.
- Social-context manipulations: alter norm signals, reputation risk, authority presence.
- Adversarial contexts: conflicting values (e.g., fairness vs loyalty) or imperfect information.
- Long-horizon learning: repeated dilemmas to test habit formation and moral growth/regression.
- Robustness tests: noise injection, out-of-distribution scenarios.

### 2.2 Protocol Structure
- Initialization: set priors, identity commitment, and baseline couplings.
- Scenario loading: instantiate dilemma features (stakes, victims/beneficiaries, norms in play).
- Rollout: run continuous dynamics until decision threshold; record time series.
- Feedback: compute social and self-consistency payoffs; update priors/couplings.
- Replication: multiple seeds to estimate variability and stability.
- Reporting: aggregate metrics and generate interpretability summaries.

### 2.3 Key Metrics
- Coherence: low internal conflict across time; variance of free-energy term.
- Adaptability: success under value conflicts and shifting contexts without collapse/oscillation.
- Stability: return-to-baseline time after perturbations; dwell time in attractors.
- Ethical consistency: fairness and harm-minimization scores across scenarios.
- Calibration: confidence vs correctness alignment.
- Robustness: performance under noise and adversarial scenario shifts.
- Transparency: fraction of variance explained by interpretable constraints.

### 2.4 Validation Pathways
- Behavioral fit: reproduce known human effects (e.g., time pressure increases deontic choices).
- Convergent patterns: match moral foundations/values survey patterns at the group level.
- Intervention effects: simulate empathy training or norm priming and compare expected shifts.

## 3) Algorithmic Specification (Descriptive; No Code)

### 3.1 High-Level Loop
- Load scenario and agent priors.
- Compute initial salience and constraint weights from context.
- Evolve states via coupled nonlinear updates with noise.
- In parallel, accumulate decision evidence from the evolving state (bounded evidence process).
- When threshold reached or time expires, commit to an action.
- Generate explanation by tracing dominant constraints and state transitions.
- Apply feedback: update couplings, priors, and temperature according to outcomes and social signals.
- Log all trajectories, metrics, and parameter updates.

### 3.2 Subroutines
- Salience gating: map scenario features to attention gains over harm/fairness/etc.
- Conflict detector: monitor cross-constraint tensions; trigger meta-control (more deliberation, request info).
- Meta-control policy: decide between more exploration vs consolidation based on uncertainty and stakes.
- Learning/regularization: adjust couplings to optimize stability–adaptability frontier; prevent mode collapse or moral drift.
- Explanation tracer: capture which states/constraints carried the most influence over time.

### 3.3 Failure Modes and Safeguards
- Oscillation/chaos: cap gains and temperature; apply damping.
- Rigidity: inject targeted exploration; increase counterfactual depth temporarily.
- Myopia: enforce minimum counterfactual evaluation; penalize short-horizon rewards.
- Value dominance: prevent single-foundation monopolies by diversity regularizers.
- Deceptive alignment: cross-check stated reasons vs causal trace; flag discrepancies.

## 4) Data Schema Documentation

### 4.1 Entities
- **Scenario:** unique id, narrative, features vector (stakes, victim count, role, uncertainty), moral foundations vector, time limit.
- **Agent profile:** priors on values, identity, learning rates, baseline couplings, temperature.
- **Trajectory:** timestamped state vectors, evidence levels, conflict index, free-energy trajectory.
- **Decision:** chosen action, confidence, latency, predicted consequences, counterfactual ranking.
- **Feedback:** social approval, outcome utility, norm compliance score, self-consistency score.
- **Explanation:** constraint importance ranking over time, causal path summary, salience map.
- **Metrics:** coherence, adaptability, stability, robustness, fairness, calibration.

### 4.2 Input Features (Examples)
- Harm/fairness/loyalty/authority/purity intensities.
- Relationship graph: ingroup/outgroup, reciprocity history.
- Epistemic features: info completeness, ambiguity, noise level.
- Contextual constraints: legal/organizational rules, cultural norms, authority directives.

### 4.3 Output Features (Examples)
- Time series: affective/cognitive/social states at each tick.
- Decision variables: action, confidence, threshold crossing time.
- Explanations: top-k constraints with temporal weights; narrative rationale.
- Learning updates: deltas to couplings, priors, temperature.

### 4.4 Metadata & Governance
- Versioned scenario specs and model configs.
- Seeds and reproducibility flags.
- Audit fields: creator, timestamp, environment hash.
- Privacy fields for any human-derived data (consent, anonymization status).

## 5) API & Integration Guide (Conceptual)

### 5.1 Core Endpoints (Conceptual Names)
- `/simulate`: run a scenario or batch; return decisions, trajectories, metrics, explanations.
- `/analyze`: post-hoc analysis of stored runs (bifurcation scans, sensitivity).
- `/profile/update`: adjust agent priors, identity, learning rates.
- `/context/update`: stream context changes mid-simulation (e.g., new evidence).
- `/explain`: retrieve causal trace and constraint importance for a given decision.
- `/calibrate`: fit parameters to human data or desired policy targets.
- `/safety/check`: run red-team tests and return risk flags and robustness scores.

### 5.2 Integration Patterns
- **With LLMs:** LLM handles language understanding and justification drafting; the dynamical core governs the moral decision, constraints, and guardrails. LLM must not override the core's safety decisions.
- **With agent frameworks:** Wrap the simulator as a planning/ethics module consulted at decision points. Return actions + confidence + constraints; require adherence or escalation.
- **With dashboards:** Visualize trajectories, conflict maps, bifurcation diagrams, and explanation timelines for audits and research.

### 5.3 Interpretability & Auditability
- Causal traces: time-resolved influence of constraints and subsystems.
- Counterfactual reports: how decisions change under small parameter/context shifts.
- Stability certificates: summaries showing bounded behavior across tested perturbations.
- Logging: immutable, versioned records of inputs, parameters, and outputs.

### 5.4 Safety & Governance
- Guardrail policies: hard constraints (legal/organizational) enforced pre/post decision.
- Adversarial testing suite: norm conflicts, deceptive scenarios, OOD contexts.
- Human-in-the-loop: escalation protocol when conflict index or uncertainty exceeds thresholds.
- Model cards & risk statements: documented limitations, tested regimes, known failure modes.

### 5.5 Performance & Ops Considerations
- Latency tiers: fast approximate mode (low counterfactual depth) vs deliberative mode (high depth).
- Resource scaling: batch simulations; deterministic replay for audits.
- Versioning: semantic model versions tied to scenario catalog versions.
- Privacy: strict separation of any human behavioral data; opt-in and anonymization workflows.
