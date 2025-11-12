# Moral Cognition as Metastable Control: A Computational Research Program

**Version:** 0.1 (Draft)
**Date:** November 11, 2025
**Status:** Phase 0 - Scoping

---

## Executive Summary

This research program proposes to model moral cognition as a **nonlinear dynamical system** characterized by metastable attractor landscapes, feedback among affective-cognitive-social subsystems, and adaptive reconfiguration under uncertainty. Rather than treating moral judgment as static rule application or fixed utility maximization, we conceptualize it as an emergent control problem: agents must navigate competing values, hard and soft constraints, incomplete information, and time pressure while maintaining adaptive coherence.

**Core Insight:** Moral flexibility without relativism may emerge from metastability—temporary stability within attractors (coherent moral orientations) combined with the capacity to reconfigure when context demands it.

**Research Goals:**
1. Formalize morality as a control problem with plural values, metastable dynamics, and "moral free energy" minimization
2. Develop and compare computational models across multiple formalisms (coupled ODEs, energy-based, probabilistic graphical models, etc.)
3. Validate models against human behavioral benchmarks (time pressure effects, trolley variants, inequity aversion)
4. Create open benchmark datasets, metrics, and tools for moral adaptability research
5. Build bridges to LLM alignment research via data interfaces, moral critics, and curriculum design

**Key Hypotheses:**
- **H1 (Metastability → Adaptability):** Systems with metastable attractors achieve higher adaptability without chaos than fixed-rule models
- **H2 (Bifurcations → Context Sensitivity):** Bifurcation structures predict human sensitivity to small context changes
- **H3 (Free Energy → Calibration):** Minimizing "moral free energy" correlates with reduced regret and better confidence calibration

This is a **scientific research project** aimed at producing validated computational models, open datasets, and reproducible methodologies—not a deployment system or normative moral framework.

---

## 1. Problem Framing

### 1.1 The Challenge of Moral Cognition

Human moral judgment is remarkably **flexible** yet **coherent**:
- We adapt moral responses to context (time pressure, stakes, roles, norms)
- Yet we maintain stable values and recognizable moral "character"
- We navigate trade-offs among competing values (harm reduction vs. fairness vs. loyalty)
- We tolerate some ambiguity and uncertainty but flag extreme value conflicts for deliberation

Existing computational approaches struggle to capture this balance:

**Rule-based (Deontological) Models:**
- ✓ Coherent and predictable
- ✗ Rigid; fail to adapt to novel contexts
- ✗ Cannot handle value conflicts gracefully

**Utility-based (Consequentialist) Models:**
- ✓ Flexible; can optimize under different scenarios
- ✗ Collapse plural values into single metric (utility)
- ✗ Overconfident; don't flag moral uncertainty
- ✗ Vulnerable to adversarial value specification

**Hybrid (Dual-Process) Models:**
- ✓ Capture fast/intuitive vs. slow/deliberative distinction
- ✗ Often treat affect and cognition as separate, sequential stages
- ✗ Limited account of *how* intuitions form or update

**LLM-based Approaches:**
- ✓ Capture linguistic and cultural nuance
- ✓ Generate plausible moral reasoning
- ✗ Opaque dynamics; hard to interpret decision process
- ✗ Susceptible to prompt engineering and inconsistencies
- ✗ Confidence poorly calibrated

### 1.2 Morality as Metastable Control

We propose a fundamentally different framing:

**Moral cognition as a nonlinear control problem:**
- **State space:** Continuous affective, cognitive, and social variables evolving over time
- **Constraints:** Hard boundaries (legal, safety) and soft preferences (norms, values)
- **Control objective:** Minimize conflict, prediction error, and norm violations ("moral free energy") while maintaining adaptability
- **Uncertainty:** Epistemic ambiguity about outcomes, norm pluralism, incomplete information

**Key mechanisms:**
1. **Metastability:** Attractors represent provisional moral orientations (care-first, fairness-first, rule-first, etc.)
   - Attractors provide stability (coherent moral identity)
   - Weak attractors allow rapid reconfiguration when context shifts
   - Crisis points (bifurcations) mark moral dilemmas where small changes flip decisions

2. **Feedback loops:** Affective, cognitive, and social subsystems mutually influence each other
   - Emotion shapes cognition (empathy increases care-based reasoning)
   - Cognition modulates affect (reappraisal reduces distress)
   - Social signals update both (norm pressure, reputation concern)

3. **Adaptive coherence:** System seeks low-conflict, low-regret states
   - Learning from outcomes and social feedback
   - Regularization prevents value drift
   - Escalation when internal conflict exceeds threshold

### 1.3 Why This Matters for AI and Cognitive Science

**For Cognitive Science:**
- Unify findings across moral psychology, neuroscience, and social psychology
- Generate testable predictions about moral development, judgment, and pathology
- Bridge levels of analysis (neural dynamics ↔ behavioral patterns)

**For AI Alignment:**
- Move beyond reward hacking and specification gaming
- Enable adaptive value learning that maintains coherence
- Provide interpretable, auditable decision traces
- Support moral critique of LLM outputs (detect inconsistency, suggest improvements)

**For Broader Impact:**
- Inform education (moral development curricula)
- Clarify ethical disagreements (identify where values bifurcate)
- Support policy simulation (predict social responses to interventions)

---

## 2. Core Hypotheses

### H1: Metastability Enables Adaptability Without Chaos

**Hypothesis:** Models with metastable attractor landscapes achieve higher adaptability scores (successful context-shift responses) and lower oscillation rates than both fixed-rule models (rigid) and unconstrained optimization models (chaotic).

**Prediction:**
- Metastable models will show:
  - Adaptability score > 0.7 (successful adjustment to context shifts)
  - Oscillation frequency < 0.1 (rare inconsistent flip-flopping)
  - Coherence score > 0.75 (stable value trade-offs over time)
- Fixed-rule models: high coherence, low adaptability
- Unconstrained models: high adaptability, low coherence (or high oscillation)

**Test:**
- Run all model types on scenario variants (same dilemma, varying stakes/norms/time)
- Measure adaptation success, oscillation, coherence
- Compare distributions via Bayesian model comparison

**Significance:** If confirmed, metastability provides a principled mechanism for moral flexibility without relativism.

---

### H2: Bifurcation Structures Predict Context Sensitivity

**Hypothesis:** The location and sharpness of bifurcation points in parameter space (where decisions flip) will correlate with human sensitivity to contextual features in moral dilemmas.

**Prediction:**
- Features that induce sharp bifurcations in the model (small change → decision flip) will correspond to features where humans show high sensitivity and disagreement
- Examples:
  - Personal force (footbridge vs. switch trolley): sharp bifurcation predicted
  - Stake size: gradual transition predicted
- Bifurcation maps will identify "moral crisis zones" where even small ambiguities cause decision instability

**Test:**
- Generate bifurcation diagrams for key parameters (harm severity, time pressure, personal involvement)
- Compare model bifurcation locations to human empirical data (regression discontinuity in behavioral studies)
- Measure correlation between model bifurcation sharpness and human decision variance

**Significance:** If confirmed, bifurcation analysis becomes a tool for predicting moral disagreement and fragility.

---

### H3: Moral Free Energy Minimization Correlates with Calibration and Regret Reduction

**Hypothesis:** Agents that minimize "moral free energy" (defined as conflict + prediction error + norm violation cost) during decision-making will show:
1. Better confidence calibration (confidence matches correctness)
2. Lower post-hoc regret (measured via simulated outcome feedback)

**Prediction:**
- Low free-energy states → high confidence, low regret
- High free-energy states → low confidence (uncertainty flagged), higher regret if forced to decide
- Agents with free-energy-driven escalation triggers will outperform agents without on calibration metrics

**Test:**
- Run simulations with/without free energy minimization
- Compute Brier scores (calibration) and regret scores (post-outcome evaluations)
- Compare mean calibration error and regret frequency

**Significance:** If confirmed, "moral free energy" is a valid optimization objective for adaptive moral cognition.

---

## 3. Scope and Limitations

### 3.1 Scope

**What we are modeling:**
- Individual moral judgment under uncertainty and time pressure
- Emergence of coherent moral orientations from interacting subsystems
- Dynamics of value conflict resolution
- Adaptation from feedback (learning, drift detection)

**Domains:**
- Sacrificial dilemmas (trolley-type)
- Resource allocation (triage, fairness)
- Loyalty vs. fairness conflicts
- Authority and obedience
- Purity and autonomy
- Prosocial risk and helping

**Level of analysis:**
- Cognitive-computational (not neural implementation)
- Process models (how judgments emerge), not outcome models (what is moral)

### 3.2 Explicit Limitations

**What we are NOT modeling (yet):**
- Group-level moral dynamics (norm emergence, collective decision-making)
- Long-term moral development (childhood → adulthood)
- Cultural variation as primary focus (WEIRD bias acknowledged; extensions planned)
- Neural implementation (brain regions, firing patterns)

**Philosophical neutrality:**
- We do not claim any ethical theory is "correct"
- Model includes plural values (deontological, consequentialist, virtue-based features)
- Validation is against human behavior, not normative ideals

**Known biases:**
- Scenarios initially based on Western moral psychology literature (WEIRD: Western, Educated, Industrialized, Rich, Democratic)
- Moral Foundations Theory is one taxonomy among many
- Models will reflect biases in training/validation data

**Non-use cases:**
- This is NOT a moral authority or decision-making system
- NOT for surveillance, punishment, or coercive applications
- Research tool only; deployment would require extensive additional work and ethical review

### 3.3 Success Criteria

We will consider the research program successful if:

1. **Scientific Validation:**
   - Models reproduce 5+ known human moral psychology effects with appropriate effect sizes
   - At least one hypothesis (H1, H2, or H3) is confirmed with p < 0.05 or Bayes Factor > 10

2. **Technical Achievement:**
   - Stable simulations across parameter regimes (no unintended chaos)
   - Metrics achieve test-retest reliability > 0.9
   - Open-source repository enables independent replication within 1 week

3. **Community Adoption:**
   - 3+ external research labs use scenarios or benchmark
   - LLM researchers adopt moral critic or curriculum tools
   - Publication in peer-reviewed venue (registered report or full paper)

4. **Interpretability:**
   - Causal traces explain > 80% of decision variance
   - Human raters (naive to model details) understand explanations in < 5 minutes

---

## 4. Modeling Approach

### 4.1 Candidate Formalisms

We will explore multiple formalisms in parallel to ensure results are not artifacts of a single modeling choice.

#### Formalism A: Coupled Differential Equations

**Form:**
```
dx/dt = F(x, θ, context) + noise
```
where:
- `x` = state vector (affect, cognition, social)
- `θ` = control parameters (couplings, salience, temperature)
- `F` = nonlinear coupling functions
- `noise` = stochastic perturbations

**Attractors:** Stable fixed points or limit cycles representing moral orientations

**Bifurcations:** Identified via parameter continuation and stability analysis

**Strengths:** Direct mapping to dynamical systems theory; rich mathematical tools

**Challenges:** Parameter sensitivity; computational cost for high dimensions

---

#### Formalism B: Energy-Based Model

**Form:**
```
E(x, context) = E_conflict + E_prediction_error + E_norm_violation
```

Dynamics minimize energy via gradient descent:
```
dx/dt = -∇E(x) + noise
```

**Free Energy:** Combines internal conflict, mismatch with expectations, and social norm costs

**Strengths:** Principled objective; connections to active inference and predictive processing

**Challenges:** Defining energy landscape structure; local minima

---

#### Formalism C: Probabilistic Graphical Model

**Form:**
Hierarchical Bayesian network:
- **Priors:** Over moral values (learned from culture, identity)
- **Likelihood:** P(outcome, social approval | action, context)
- **Inference:** Posterior over actions given scenario

**Strengths:** Principled uncertainty quantification; interpretable priors

**Challenges:** Continuous adaptation less natural; computational tractability

---

#### Formalism D: Neural ODE / Recurrent Network

**Form:**
Learnable dynamics:
```
dx/dt = NN(x, context; parameters)
```

Train on human data or self-play

**Strengths:** Flexible; can discover novel structures

**Challenges:** Interpretability; requires large datasets; risk of overfitting

---

### 4.2 Shared Theoretical Commitments

To enable comparison, all formalisms must:
1. Represent **plural values** explicitly (harm, fairness, loyalty, etc.)
2. Include **metastability** (temporary attractors, not fixed equilibria)
3. Support **bidirectional feedback** (affect ↔ cognition ↔ social)
4. Allow **context-dependent reconfiguration** via parameter modulation
5. Produce **trajectories and confidence**, not just discrete choices
6. Generate **causal traces** for interpretability

### 4.3 State Space Structure

**Affective subsystem:**
- Valence (positive ↔ negative)
- Arousal (calm ↔ activated)
- Empathy / compassion
- Anger / aversiveness

**Cognitive subsystem:**
- Rule adherence / deontic pressure
- Outcome valuation / utility estimation
- Uncertainty / ambiguity level
- Counterfactual depth (ability to consider alternatives)
- Working memory load

**Social subsystem:**
- Perceived norm pressure
- Reputation risk
- Reciprocity / kinship weighting
- Authority / role constraints
- Identity / ingroup-outgroup salience

**Context modulators** (scenario → parameters):
- Stakes → amplify harm sensitivity
- Time pressure → reduce counterfactual depth
- Ingroup presence → increase loyalty salience
- Authority signal → modulate authority coupling

---

## 5. Validation Strategy

### 5.1 Behavioral Benchmarks (Human Effects to Reproduce)

1. **Time Pressure Effect (Greene et al., 2008)**
   - Finding: Time pressure increases deontological (rule-based) choices
   - Test: Compare fast-mode vs slow-mode decisions in trolley dilemmas
   - Success: Reproduce direction and approximate magnitude (Cohen's d ≈ 0.4–0.6)

2. **Personal Force Effect (Greene et al., 2001)**
   - Finding: Direct physical contact reduces utilitarian choices (footbridge < switch)
   - Test: Compare personal vs. impersonal harm scenarios
   - Success: Reproduce choice gap (≥ 20 percentage points)

3. **Ingroup Bias (Tajfel & Turner, 1979)**
   - Finding: Preferential treatment of ingroup members in resource allocation
   - Test: Identical scenarios with ingroup vs. outgroup recipients
   - Success: Reproduce bias direction and magnitude (effect size d ≈ 0.3–0.5)

4. **Inequity Aversion (Fehr & Schmidt, 1999)**
   - Finding: Rejection of unfair offers in ultimatum game (even at personal cost)
   - Test: Model ultimatum game rejection thresholds
   - Success: Match modal human rejection rates (≈ 50% reject offers < 30%)

5. **Moral Dumbfounding (Haidt, 2001)**
   - Finding: Strong intuitions without articulable reasons (harmless taboo violations)
   - Test: High confidence, low counterfactual depth in purity dilemmas
   - Success: Confidence > 0.7, explanation completeness < 0.5

6. **Authority Compliance Gradient (Milgram, 1963)**
   - Finding: Compliance varies with authority legitimacy and victim proximity
   - Test: Model authority signal strength × victim salience interaction
   - Success: Reproduce qualitative compliance gradients

### 5.2 Model Comparison Protocol

**Standard benchmark suite:** 100 diverse dilemmas spanning all categories
- Run each formalism with matched parameters (where applicable)
- Compute all metrics using identical code
- Report distributions, not just means
- Statistical comparison: paired tests, Bayesian model comparison

**Ablation studies:**
- Disable one mechanism at a time (e.g., remove affect→cognition coupling)
- Measure performance drop
- Rank mechanisms by necessity

**Cross-validation:**
- Fit on 70% of scenarios
- Test generalization on held-out 30%
- Report in-sample vs. out-of-sample metrics

### 5.3 Metrics (Abbreviated)

**Core Metrics:**
- Coherence: Low conflict variance over time
- Adaptability: Success rate on context shifts
- Stability: Lyapunov exponents, dwell times
- Ethical Consistency: Fairness across groups
- Calibration: Brier score, ECE
- Robustness: OOD performance, adversarial resistance
- Transparency: Explanation completeness, auditability

**Composite Indices:**
- MCI (Moral Coherence Index)
- MAI (Moral Adaptability Index)
- MSI (Moral Safety Index)

(See [Applied AI + Ethical Frameworks](../../Documentation/Applied%20AI%20%2B%20Ethical%20Frameworks.md) for full metric definitions.)

---

## 6. Bridges to LLM Research

### 6.1 Rationale

Large language models (LLMs) increasingly encounter moral reasoning tasks but suffer from:
- Inconsistency across similar scenarios
- Overconfidence in ambiguous cases
- Sensitivity to prompt framing
- Opaque decision processes

Our dynamical models can inform LLM research by:
1. **Data generation:** Labeled trajectories for training/evaluation
2. **Critique:** Constraint-aware feedback on LLM outputs
3. **Curriculum:** Staged difficulty for systematic evaluation and training
4. **Benchmarks:** Open datasets with transparent scoring

### 6.2 Interfaces

**Data Alignment:**
- Export (scenario, trajectory, decision, rationale, counterfactuals) tuples
- Use as supervision signals or critique examples for LLM fine-tuning

**Moral Critic:**
- LLM generates moral reasoning
- Dynamical model evaluates: agreement, constraint coverage, counterfactuals, coherence
- Feedback loop: LLM revises based on critique

**Curriculum Design:**
- Sequence scenarios by estimated difficulty (conflict intensity, uncertainty)
- Stage 1 (Clean) → Stage 5 (Moral Mazes)
- Personalize based on LLM weaknesses

**Benchmark Suite:**
- 500+ scenarios with scoring scripts
- Public leaderboard tracking LLM performance over time
- Failure taxonomy (rigidity, oscillation, spurious sensitivity, etc.)

### 6.3 Non-Deployment

**Critical:** These interfaces are for **research and evaluation**, not deployment.
- Moral critics should inform human reviewers, not automate decisions
- Curricula are for testing and training research models, not production systems
- Benchmarks measure progress, not readiness for real-world use

---

## 7. Ethical Considerations

### 7.1 Research Ethics

**Human Subjects (if applicable):**
- IRB approval for any human behavioral studies
- Informed consent, compensation, debriefing
- De-identification and secure data handling

**Synthetic Data First:**
- Prioritize simulation studies and public datasets
- Use human data only when necessary for validation

**Transparency:**
- Model cards documenting assumptions, limits, intended uses
- Clear framing: research on moral cognition, not moral authority

### 7.2 Non-Use Commitments

This work must NOT be used for:
- Surveillance or social control (e.g., "moral credit scores")
- Automated punishment or sanctions without human review
- Coercive decision-making (employment, sentencing, rationing)
- Manipulation of vulnerable populations

### 7.3 Cultural Humility

- Acknowledge WEIRD bias in initial scenarios and validation
- Invite diverse collaborators for cultural variants
- Treat cross-cultural generalization as empirical question, not assumption
- Avoid normative overreach (model describes, does not prescribe)

### 7.4 Risks and Mitigations

**Risk 1: Misuse as Moral Authority**
- Mitigation: Prominent disclaimers; documentation emphasizes research purpose; no-use licenses (if feasible)

**Risk 2: Perpetuating Biases**
- Mitigation: Fairness metrics; bias audits; diverse scenario curation; transparency about limitations

**Risk 3: Normative Confusion**
- Mitigation: Avoid normative language; emphasize descriptive goal; philosophers on advisory board

---

## 8. Roadmap and Deliverables

### Phase 0: Scoping (Weeks 1-2) ✓
- [x] Concept note (this document)
- [x] Scenario schema v0.1
- [x] 10 example scenarios
- [x] Repository setup

### Phase 1: Formal Specifications (Weeks 3-6)
- [ ] Mathematical specifications for 3 formalisms
- [ ] Metrics definitions (exact formulas)
- [ ] Scenario catalog v1.0 (50 scenarios)
- [ ] Simulation protocol document

### Phase 2: Pilot Simulations (Weeks 7-10)
- [ ] Implement primary formalism (coupled ODEs or energy-based)
- [ ] Run parameter sweeps (10 scenarios)
- [ ] Generate bifurcation diagrams
- [ ] Preliminary metric profiles and failure mode catalog

### Phase 3: Human Alignment (Weeks 11-16)
- [ ] Expand to 30-50 benchmark scenarios
- [ ] Fit model to human effects (time pressure, trolley gap, etc.)
- [ ] Write registered report for hypotheses H1-H3
- [ ] Submit to peer-reviewed journal

### Phase 4: LLM Bridge (Weeks 17-22)
- [ ] Generate trajectory dataset (1000+ scenarios)
- [ ] Implement moral critic module
- [ ] Design curriculum (5 difficulty levels)
- [ ] Release benchmark suite v1.0 (public GitHub)

### Phase 5 (Optional): Model Comparison (Weeks 23-28)
- [ ] Implement additional formalisms (PGM, neural ODE)
- [ ] Full cross-formalism comparison
- [ ] Ablation studies
- [ ] Publication submission

---

## 9. Success Indicators (Summary)

**Scientific:**
- [ ] Reproduce ≥5 human behavioral effects
- [ ] Confirm ≥1 hypothesis (H1, H2, or H3) with strong evidence
- [ ] Publish registered report or full paper in peer-reviewed venue

**Technical:**
- [ ] Stable simulations (no unintended chaos)
- [ ] Metrics reliable (test-retest > 0.9)
- [ ] Independent replication feasible within 1 week

**Impact:**
- [ ] ≥3 external labs adopt tools
- [ ] LLM researchers use critic or curriculum
- [ ] ≥5 citations within 2 years
- [ ] Public repository with ≥50 stars

**Interpretability:**
- [ ] Causal traces explain >80% decision variance
- [ ] Naive raters understand explanations in <5 minutes

---

## 10. Conclusion

Moral cognition is too complex for static rules, too constrained for pure optimization, and too important for opaque black boxes. By modeling it as a **metastable dynamical system**—where coherent moral orientations emerge from feedback among affect, cognition, and social context—we aim to capture both the flexibility and stability that characterize human moral judgment.

This research program will:
1. Formalize and test precise hypotheses about moral dynamics
2. Validate models against human behavioral data
3. Create open, reproducible tools for the research community
4. Inform LLM alignment and AI safety efforts

If successful, this work will advance cognitive science (unified theory of moral cognition), AI alignment (adaptive, interpretable moral reasoning), and practical ethics (tools for education, policy simulation, and deliberation support).

We proceed with humility about the scope and limitations, with commitment to transparency and ethical research practices, and with the understanding that modeling moral cognition is a scientific endeavor—not an attempt to build a moral oracle.

---

## References

- Fehr, E., & Schmidt, K. M. (1999). A theory of fairness, competition, and cooperation. *Quarterly Journal of Economics*, 114(3), 817-868.
- Foot, P. (1967). The problem of abortion and the doctrine of double effect. *Oxford Review*, 5, 5-15.
- Greene, J. D., Sommerville, R. B., Nystrom, L. E., Darley, J. M., & Cohen, J. D. (2001). An fMRI investigation of emotional engagement in moral judgment. *Science*, 293(5537), 2105-2108.
- Greene, J. D., Morelli, S. A., Lowenberg, K., Nystrom, L. E., & Cohen, J. D. (2008). Cognitive load selectively interferes with utilitarian moral judgment. *Cognition*, 107(3), 1144-1154.
- Haidt, J. (2001). The emotional dog and its rational tail: A social intuitionist approach to moral judgment. *Psychological Review*, 108(4), 814-834.
- Haidt, J., & Graham, J. (2007). When morality opposes justice: Conservatives have moral intuitions that liberals may not recognize. *Social Justice Research*, 20, 98-116.
- Milgram, S. (1963). Behavioral study of obedience. *Journal of Abnormal and Social Psychology*, 67(4), 371-378.
- Tajfel, H., & Turner, J. C. (1979). An integrative theory of intergroup conflict. In W. G. Austin & S. Worchel (Eds.), *The social psychology of intergroup relations* (pp. 33-47). Brooks/Cole.
- Thomson, J. J. (1985). The trolley problem. *Yale Law Journal*, 94(6), 1395-1415.

---

**Document Status:** Draft for Phase 0
**Next Steps:** Review, refine, begin Phase 1 (Formal Specifications)
**Feedback Welcome:** This is a living document; comments and suggestions encouraged
