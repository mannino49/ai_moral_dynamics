# AI Moral Cognition: A Neurosymbolic Framework for Moral Alignment

**Version:** 1.0
**Date:** November 11, 2025
**Status:** Conceptual Integration with Existing Research Program

---

## Executive Summary

This document presents a **neurosymbolic approach to AI moral alignment** that integrates with the existing dynamical systems research program. While the original project models moral cognition as a metastable dynamical system, this framework adds a complementary perspective: combining neural networks (for intuitive, context-sensitive moral perception) with symbolic reasoning (for explicit ethical rules and deliberation).

The key insight is that human morality operates through **dual processes**—fast intuition and slow deliberation—and that effective AI moral alignment requires both. This neurosymbolic architecture provides a practical implementation pathway for the theoretical insights from the dynamical systems approach.

---

## The Problem: AI Moral Alignment

### Current Challenge

AI systems increasingly influence decisions with moral consequences:
- **Resource allocation**: Healthcare triage, disaster relief, hiring
- **Content moderation**: Balancing free speech and harm prevention
- **Recommendation systems**: What content shapes human values and behavior
- **Automated interventions**: When to escalate, override, or defer to humans

Yet current approaches have critical limitations:
- **Data-driven models (LLMs)**: Reflect moral patterns in training data but don't *reason* about them
  - Inconsistent across similar scenarios
  - Opaque decision processes
  - Vulnerable to prompt engineering
  - Poor calibration of moral uncertainty

- **Rule-based systems**: Rigid, fail to adapt to context
  - Cannot handle novel situations
  - Struggle with value conflicts
  - Miss nuance and cultural variation

- **Utility maximization**: Collapses plural values into single metrics
  - Vulnerable to reward hacking
  - Misses deontological constraints (some things shouldn't be traded off)
  - Overconfident in ambiguous cases

### What's Needed

An AI system that can:
1. **Perceive** moral salience in context (harm, fairness, consent, power dynamics)
2. **Reason** explicitly about ethical principles and trade-offs
3. **Balance** competing moral frameworks (rights, consequences, care, virtue)
4. **Adapt** to context while maintaining coherent values
5. **Explain** decisions transparently with ethical justifications
6. **Recognize uncertainty** and escalate when appropriate

---

## Core Idea: Neurosymbolic Moral Cognition

### Theoretical Foundation

Human morality emerges from **dynamic interplay between two systems**:

**System 1: Intuition** (Fast, Automatic, Context-Sensitive)
- Emotional and social reasoning
- Pattern recognition from experience
- Empathic responses
- Cultural norm internalization
- *Example*: Immediate gut reaction to unfairness or harm

**System 2: Deliberation** (Slow, Reflective, Rule-Based)
- Explicit ethical reasoning
- Logical consistency checking
- Counterfactual comparison
- Principled trade-off evaluation
- *Example*: Weighing rights against consequences in a trolley dilemma

### Key Insight

Neither system alone is sufficient:
- **Intuition without deliberation** → inconsistent, biased, vulnerable to manipulation
- **Deliberation without intuition** → rigid, context-blind, computationally intractable

**Effective moral cognition requires both** in dynamic equilibrium—exactly what the metastable dynamical systems model captures, and what neurosymbolic AI can implement.

---

## Proposed Architecture

### Four-Layer Neurosymbolic System

```
┌─────────────────────────────────────────────────────┐
│              EXPLANATION LAYER                      │
│  (Human-readable rationales, uncertainty markers)   │
└─────────────────────────────────────────────────────┘
                         ▲
                         │
┌─────────────────────────────────────────────────────┐
│           META-CONTROLLER (Arbiter)                 │
│  • Integrate neural + symbolic outputs              │
│  • Balance competing moral frameworks               │
│  • Manage uncertainty and conflict                  │
│  • Trigger escalation when needed                   │
└─────────────────────────────────────────────────────┘
          ▲                           ▲
          │                           │
┌─────────────────────┐   ┌───────────────────────────┐
│  NEURAL PERCEPTION  │   │  SYMBOLIC REASONING       │
│  & INTUITION        │   │  & ETHICS                 │
│                     │   │                           │
│  • Moral salience   │   │  • Explicit rules         │
│  • Context features │   │  • Ethical frameworks     │
│  • Emotional cues   │   │  • Logic-based reasoning  │
│  • Pattern matching │   │  • Counterfactuals        │
│  • "Moral hunches"  │   │  • Constraint checking    │
└─────────────────────┘   └───────────────────────────┘
          ▲                           ▲
          │                           │
          └───────────┬───────────────┘
                      │
              ┌───────────────┐
              │   SCENARIO    │
              │     INPUT     │
              └───────────────┘
```

---

## Layer Specifications

### 1. Neural Perception & Intuition Layer

**Purpose**: Learn moral salience from examples—detect morally relevant features in context

**Capabilities**:
- **Feature extraction**: Identify harm, consent, fairness, power dynamics, vulnerability
- **Contextual embedding**: Represent scenarios in rich semantic space
- **Moral pattern recognition**: "This situation resembles past cases where X was wrong"
- **Emotional/empathic simulation**: Model stakeholder perspectives and suffering
- **Uncertainty quantification**: Express confidence in moral assessments

**Technical Implementation**:
- Fine-tuned transformer models (e.g., LLM-based) on moral scenario datasets
- Trained on:
  - Moral dilemma datasets (this project's scenario catalog)
  - Human moral judgments and justifications
  - Ethical case studies from philosophy and law
- Outputs: Continuous-valued moral feature vectors (harm severity, fairness violations, consent issues, etc.)

**Strengths**:
- Context-sensitive
- Handles ambiguity and nuance
- Learns from human examples
- Fast, parallel processing

**Limitations**:
- Opaque reasoning
- May reflect biases in training data
- Can be inconsistent
- Overconfident without symbolic grounding

---

### 2. Symbolic Ethics & Reasoning Layer

**Purpose**: Encode explicit moral rules and perform logic-based ethical reasoning

**Capabilities**:
- **Rule encoding**: Represent ethical principles formally
  - Deontological rules: "Do not use people as mere means"
  - Rights: "Respect autonomy and informed consent"
  - Duties: "Medical professionals have duty of care"
  - Fairness principles: "Equal consideration of interests"

- **Logical reasoning**:
  - Check consistency with rules
  - Detect conflicts between principles
  - Generate counterfactuals ("What if X were different?")
  - Verify constraint satisfaction

- **Multiple ethical frameworks**:
  - Utilitarian: Maximize well-being, minimize harm
  - Deontological: Respect rights and duties
  - Care ethics: Preserve relationships and reduce suffering
  - Virtue ethics: Act according to virtuous character traits

**Technical Implementation**:
- Formal logic systems (first-order logic, deontic logic, defeasible reasoning)
- Knowledge graphs representing ethical concepts and relationships
- Constraint satisfaction and theorem proving
- Rule-based inference engines

**Strengths**:
- Transparent, auditable
- Logically consistent
- Captures non-negotiable constraints
- Enables formal verification

**Limitations**:
- Brittle in novel contexts
- Requires expert knowledge engineering
- Struggles with vague or conflicting rules
- Computationally expensive for complex reasoning

---

### 3. Meta-Controller (Arbiter) Layer

**Purpose**: Integrate neural intuitions with symbolic reasoning to produce coherent moral judgments

**Functions**:

**A. Integration**
- Weight neural "moral hunches" against symbolic rule checks
- Resolve disagreements between layers
  - When neural says "acceptable" but symbolic says "rights violation" → escalate or favor symbolic
  - When symbolic is silent but neural detects harm → investigate further

**B. Multi-Framework Balancing**
- Manage trade-offs between competing moral perspectives:
  - Utilitarian calculus (maximize good outcomes)
  - Deontological constraints (respect inviolable rights)
  - Care-based considerations (minimize suffering, maintain relationships)
  - Virtue-based character (what would a virtuous agent do?)
- Implement **moral pluralism**: respect that multiple frameworks have validity
- Use context to determine framework priority (e.g., medical contexts emphasize care and non-maleficence)

**C. Uncertainty and Conflict Management**
- **Coherence monitoring**: Detect when neural and symbolic outputs strongly diverge
- **Conflict index**: Quantify degree of moral dilemma
- **Escalation triggers**:
  - High uncertainty in both layers
  - Conflicting recommendations
  - High-stakes scenarios (critical harm potential)
  - Out-of-distribution detection
  - Rights violations flagged

**D. Metastability Implementation**
- This layer embodies the **dynamical systems model**:
  - Attractors = stable moral orientations (care-first, fairness-first, etc.)
  - Metastability = ability to shift orientations when context demands
  - Bifurcations = decision points where small changes flip outcomes
- Implements "moral free energy" minimization:
  - Minimize conflict between neural and symbolic
  - Minimize prediction error (surprise given moral priors)
  - Minimize norm violations

**Technical Implementation**:
- **Hybrid reasoning architecture**:
  - Bayesian decision-making to weight evidence from both layers
  - Constraint satisfaction to enforce hard boundaries
  - Dynamical system simulation for metastable decision trajectories
- **Control parameters**:
  - Layer weights (context-dependent)
  - Temperature (exploration vs. exploitation)
  - Escalation thresholds

---

### 4. Explanation Layer

**Purpose**: Generate transparent, human-readable rationales for decisions

**Outputs**:

**A. Decision Summary**
- Recommended action(s)
- Confidence level
- Key moral considerations

**B. Justification Structure**
- **Neural contributions**: "This situation resembles cases X and Y where..."
- **Symbolic reasoning**: "The following ethical principles apply: [rights respected/violated, duties fulfilled, fairness considerations]"
- **Trade-offs**: "This decision prioritizes [value A] over [value B] because..."
- **Uncertainty markers**: "Confidence is low due to [ambiguous information, conflicting frameworks, novel scenario]"

**C. Counterfactuals**
- "If [feature X] were different, the decision would change to..."
- "The decision is sensitive to [harm severity, time pressure, consent status]"
- "Minimal changes that would flip the decision: ..."

**D. Escalation Flags**
- "This scenario exceeds safe decision thresholds due to [high stakes, rights conflict, high uncertainty]"
- "Human review recommended"

**Technical Implementation**:
- Natural language generation from structured representations
- Template-based explanation with variable filling
- Causal trace visualization (which features and rules mattered most)
- Counterfactual generation from sensitivity analysis

---

## Connection to Dynamical Systems Model

### Integration with Existing Research Program

This neurosymbolic architecture **implements** the theoretical insights from the metastable dynamical systems approach:

| Dynamical Systems Concept | Neurosymbolic Implementation |
|---------------------------|------------------------------|
| **State space** (affect, cognition, social) | Neural layer captures affective/contextual features; Symbolic layer represents cognitive rules; Meta-controller integrates social norms |
| **Metastable attractors** (moral orientations) | Meta-controller maintains temporary stable configurations favoring certain frameworks/values |
| **Bifurcations** (crisis points) | Conflict detector identifies when small context changes flip decisions |
| **Moral free energy** minimization | Meta-controller objective: minimize neural-symbolic disagreement + constraint violations |
| **Feedback loops** (affect ↔ cognition ↔ social) | Iterative refinement between neural perception and symbolic reasoning |
| **Adaptation** (learning from outcomes) | Fine-tune neural weights and update symbolic rules based on feedback |

### Complementary Strengths

**Dynamical Systems Approach**:
- Theoretical rigor
- Captures temporal evolution and stability
- Models human moral psychology
- Generates testable predictions

**Neurosymbolic Implementation**:
- Practical AI architecture
- Combines learning and reasoning
- Handles real-world scenarios
- Produces interpretable decisions

Together: **Theoretically grounded, practically implementable moral AI**

---

## Scientific Contribution

### Cognitive Science
- **Dual-process model implementation**: Computational instantiation of System 1 (intuition) and System 2 (deliberation)
- **Testbed for moral psychology**: Can simulate human moral judgment patterns and compare to behavioral data
- **Hypothesis testing**: Validate predictions about metastability, bifurcations, and free energy minimization

### AI Alignment
- **Technical moral alignment**: Move beyond data-driven pattern matching to principled moral reasoning
- **Normative uncertainty handling**: Explicitly represent and balance competing ethical frameworks
- **Transparency and auditability**: Causal traces enable verification and critique
- **Scalable oversight**: Automatic escalation reduces need for constant human review

### Philosophy and Ethics
- **Moral pluralism formalization**: Computational treatment of multiple valid ethical perspectives
- **Applied ethics tool**: Support for analyzing complex real-world moral dilemmas
- **Normative modeling**: Explore how different ethical theories interact in practice

---

## Applications

### 1. AI Governance
**Use Case**: Transparent moral reasoning for automated decision systems

**Example Domains**:
- Content moderation (balance free speech and harm prevention)
- Automated triage (healthcare resource allocation)
- Recommendation systems (ethical content curation)
- Autonomous systems (when to defer to human oversight)

**Value**:
- Auditable decisions
- Consistent application of ethical principles
- Reduced risk of unintended harm
- Public accountability

---

### 2. Education & Policy
**Use Case**: Training AI models that explain ethical trade-offs to humans

**Example Domains**:
- Ethics education (interactive case studies)
- Policy simulation (predict moral responses to interventions)
- Professional training (medical ethics, legal reasoning, business ethics)
- Public deliberation (explore stakeholder perspectives)

**Value**:
- Enhanced moral reasoning skills
- Better understanding of value conflicts
- Informed policy decisions
- Inclusive deliberation

---

### 3. Human-AI Collaboration
**Use Case**: Supporting moral deliberation in teams

**Example Domains**:
- Healthcare (treatment decisions with ethical dimensions)
- Legal (sentencing, parole, custody)
- Corporate ethics (whistleblowing, conflicts of interest)
- Crisis management (triage, resource allocation under pressure)

**Value**:
- Structured moral reasoning
- Diverse perspective consideration
- Reduced cognitive burden under stress
- Improved decision quality

---

## Pilot Implementation (6-10 Weeks)

### Minimal Working Prototype

**Goal**: Demonstrate core architecture with basic functionality

**Scope**:
- **Scenario input**: Text-based moral dilemmas (use existing scenario catalog)
- **Neural layer**: Fine-tuned LLM for moral feature extraction
- **Symbolic layer**: Two ethical frameworks (rights-based and harm/benefit utilitarian)
- **Meta-controller**: Simple weighted integration with conflict detection
- **Explanation output**: Structured justifications with framework contributions

### Phase 1: Setup (Week 1-2)

**Tasks**:
1. Select 20-30 scenarios from existing catalog spanning different moral categories
2. Define target moral features for neural extraction:
   - Harm severity (0-5)
   - Consent status (present/absent/unclear)
   - Fairness violations (0-5)
   - Vulnerability of affected parties (0-5)
   - Rights at stake (autonomy, bodily integrity, property, etc.)

3. Formalize two ethical frameworks in logic:
   - **Deontological**:
     - "Respect autonomy" → requires informed consent
     - "Do no harm" → prohibit actions causing severe harm without justification
     - "Fairness" → equal consideration of interests
   - **Utilitarian**:
     - Maximize (total well-being) - (total harm)
     - Weight by number of people affected
     - Consider probability of outcomes

4. Design meta-controller decision logic:
   - If deontological says "prohibited" → reject action (hard constraint)
   - If deontological says "permissible" → use utilitarian calculus for optimization
   - If uncertainty high or frameworks conflict → escalate

### Phase 2: Neural Layer Development (Week 2-4)

**Tasks**:
1. Fine-tune LLM (e.g., GPT-4, Claude, or open-source model) on scenario feature extraction
   - Training data: scenarios with human-annotated moral features
   - Prompt engineering for feature elicitation
   - Few-shot learning examples

2. Implement uncertainty quantification:
   - Multiple sampling for confidence intervals
   - Ensemble methods
   - Explicit "I don't know" detection

3. Validate neural outputs:
   - Compare to human annotations on held-out scenarios
   - Measure accuracy, calibration, consistency

### Phase 3: Symbolic Layer Development (Week 3-5)

**Tasks**:
1. Implement rule-based reasoning engine:
   - First-order logic or production rule system
   - Encode deontological and utilitarian frameworks
   - Constraint checking and conflict detection

2. Create knowledge base:
   - Ethical principles and their logical representations
   - Domain-specific rules (medical ethics, professional codes)
   - Exception conditions and context modifiers

3. Implement counterfactual generator:
   - Identify decision-critical features
   - Generate "what if" scenarios
   - Predict decision changes

### Phase 4: Meta-Controller Integration (Week 5-7)

**Tasks**:
1. Build integration layer:
   - Weighted combination of neural and symbolic outputs
   - Conflict detection (when layers disagree)
   - Context-sensitive framework prioritization

2. Implement escalation logic:
   - High-stakes scenarios (harm_severity ≥ 4)
   - High uncertainty (confidence < 0.6 in either layer)
   - Framework conflicts (deontological prohibits, utilitarian favors)
   - Out-of-distribution detection

3. Tune meta-parameters:
   - Layer weights
   - Escalation thresholds
   - Framework priorities

### Phase 5: Explanation Generation (Week 6-8)

**Tasks**:
1. Build explanation templates:
   - Decision summary
   - Neural contributions (contextual features detected)
   - Symbolic reasoning (principles applied, rules checked)
   - Trade-offs and conflicts
   - Counterfactuals
   - Uncertainty and limitations

2. Implement causal tracing:
   - Track which features influenced decision
   - Rank principles by importance
   - Visualize decision path

3. Human evaluation:
   - Understandability (naive raters)
   - Completeness (experts)
   - Utility (supports auditing and learning)

### Phase 6: Testing and Validation (Week 8-10)

**Tasks**:
1. **Functional testing**:
   - Run on full scenario catalog (50+ scenarios)
   - Verify correct integration of layers
   - Check for crashes, edge cases

2. **Behavioral validation**:
   - Compare decisions to human moral judgments
   - Reproduce known effects (time pressure, trolley gap, etc.)
   - Identify systematic deviations

3. **Explanation quality**:
   - Expert review of justifications
   - Clarity and completeness ratings
   - Auditability tests

4. **Robustness testing**:
   - Perturbation analysis (small scenario changes)
   - Adversarial scenarios (conflicting values, ambiguous info)
   - Out-of-distribution scenarios

### Deliverables

1. **Working prototype** (code + documentation)
   - Neural layer (feature extraction)
   - Symbolic layer (ethical reasoning)
   - Meta-controller (integration + escalation)
   - Explanation generator

2. **Technical report** (15-20 pages)
   - Architecture specification
   - Implementation details
   - Validation results
   - Failure modes and limitations
   - Future directions

3. **Demo scenarios** (10-15 examples)
   - Diverse moral dilemmas
   - System outputs with explanations
   - Comparison to human judgments

4. **Open-source release**
   - Code repository
   - Scenario datasets
   - Documentation and tutorials

---

## Relationship to Original Project Phases

### How This Integrates with Existing Roadmap

**Phase 0 (Complete)**: Conceptual foundations
- ✅ Scenario schema and catalog
- ✅ Theoretical framework (dynamical systems)
- ➕ **NEW**: Neurosymbolic implementation pathway

**Phase 1 (Next)**: Formal specifications
- Original: Mathematical models (ODEs, energy-based, etc.)
- **Integration**: Add neurosymbolic architecture specification
- **Synergy**: Neural layer learns parameters for dynamical model; symbolic layer encodes constraints

**Phase 2**: Pilot simulations
- Original: Implement dynamical simulator
- **Parallel track**: Implement neurosymbolic prototype (6-10 weeks)
- **Cross-validation**: Compare dynamical model outputs with neurosymbolic system

**Phase 3**: Human alignment
- Both approaches validate against behavioral benchmarks
- Neurosymbolic system provides practical testing platform
- Dynamical model provides theoretical predictions

**Phase 4**: LLM bridge
- Neurosymbolic architecture directly integrates LLMs (neural layer)
- Moral critic uses symbolic reasoning layer
- Benchmark suite evaluates both approaches

### Two Complementary Approaches

| Aspect | Dynamical Systems Model | Neurosymbolic System |
|--------|-------------------------|----------------------|
| **Focus** | Theoretical understanding of moral cognition | Practical AI moral alignment |
| **Method** | Mathematical modeling, simulation | Hybrid AI architecture |
| **Strength** | Captures temporal dynamics, metastability | Combines learning + reasoning |
| **Output** | Scientific insights, predictions | Working AI system |
| **Timeline** | Research project (6-12 months) | Rapid prototype (6-10 weeks) |
| **Validation** | Reproduce human behavioral effects | Real-world scenario testing |

**Together**: Theoretically grounded, practically deployable moral AI

---

## Success Criteria

### Technical Success
- [ ] Neural layer accurately extracts moral features (>80% agreement with human annotations)
- [ ] Symbolic layer correctly applies ethical frameworks (verified by logic experts)
- [ ] Meta-controller integrates layers without contradictions
- [ ] Explanation layer generates comprehensible justifications (<5 min to understand for naive raters)
- [ ] System runs on 50+ scenarios without failures

### Scientific Success
- [ ] Reproduces at least 3 human moral psychology effects (e.g., trolley gap, time pressure effect)
- [ ] Demonstrates metastability (stable orientations that can reconfigure)
- [ ] Identifies bifurcation points (sensitivity to context features)
- [ ] Outperforms pure neural or pure symbolic baselines on adaptability + coherence composite metric

### Impact Success
- [ ] Prototype demonstrates feasibility of neurosymbolic moral alignment
- [ ] Technical report influences AI ethics research community
- [ ] Open-source release enables external experimentation
- [ ] Identifies clear next steps for scaling and refinement

---

## Risks and Mitigations

### Technical Risks

**Risk 1**: Neural and symbolic layers produce irreconcilable conflicts
- **Mitigation**: Design meta-controller with principled conflict resolution (symbolic constraints override when safety-critical)

**Risk 2**: Symbolic rules are too rigid for real-world nuance
- **Mitigation**: Implement defeasible reasoning (rules with exceptions), use neural layer to detect when rules should flex

**Risk 3**: Computational cost too high for real-time use
- **Mitigation**: Implement fast approximate mode (neural only) and deliberative mode (full integration); use caching and batching

### Scientific Risks

**Risk 4**: System doesn't reproduce human moral patterns
- **Mitigation**: Iterative tuning of meta-controller parameters; extensive human feedback; acknowledge when system is normative vs. descriptive

**Risk 5**: Explanations are post-hoc rationalizations, not true causation
- **Mitigation**: Enforce that explanations trace actual computational path; validate with counterfactual experiments

### Ethical Risks

**Risk 6**: System encodes biases from training data or rule designers
- **Mitigation**: Diverse scenario catalog; multiple ethical frameworks; explicit bias auditing; cultural humility in documentation

**Risk 7**: Misuse for automated moral judgment without human oversight
- **Mitigation**: Clear documentation of limitations; mandatory escalation for high-stakes decisions; no-use commitments for coercive applications

**Risk 8**: Overconfidence in moral correctness
- **Mitigation**: Explicit uncertainty quantification; highlight normative pluralism; emphasize tool-for-deliberation not moral-authority framing

---

## Future Directions

### Short-term (3-6 months)
- Expand to additional ethical frameworks (care ethics, virtue ethics)
- Improve neural layer with larger fine-tuning datasets
- Implement more sophisticated meta-controller (learned integration weights)
- Cross-cultural validation with non-WEIRD scenarios

### Medium-term (6-12 months)
- Full integration with dynamical systems model (neural layer parameterizes dynamics)
- Multi-agent moral deliberation (group decision-making)
- Adaptive learning from human feedback (RLHF for moral alignment)
- Real-world pilot in low-stakes domain (e.g., ethics education)

### Long-term (1-2 years)
- Neurosymbolic moral critic for LLM outputs
- Scalable oversight infrastructure (automated escalation, human review interface)
- Cultural adaptation (region-specific ethical frameworks)
- Integration with broader AI safety ecosystem

---

## Conclusion

This neurosymbolic framework offers a **practical implementation pathway** for AI moral alignment that is:

1. **Theoretically grounded**: Builds on dual-process models of moral cognition and dynamical systems insights
2. **Technically feasible**: Combines proven neural and symbolic AI techniques
3. **Ethically principled**: Encodes multiple moral frameworks, respects normative pluralism, maintains transparency
4. **Scientifically rigorous**: Testable predictions, reproducible methods, validation against human behavior
5. **Practically valuable**: Supports real-world moral decision-making with interpretable justifications

By integrating this approach with the existing dynamical systems research program, we create a **unified project** that advances both theoretical understanding and practical AI alignment:

- **Theory** (dynamical systems model) → insights about moral cognition as metastable control
- **Implementation** (neurosymbolic architecture) → working AI system that embodies these insights
- **Validation** (behavioral benchmarks + real-world testing) → ensure scientific and practical validity

The result: **AI systems that can perceive, reason about, and explain moral decisions**—a critical step toward beneficial, human-aligned artificial intelligence.

---

**Next Steps**:
1. Review this framework with project stakeholders
2. Decide on integration strategy with existing roadmap
3. Begin Phase 1 formal specifications (include neurosymbolic architecture)
4. Launch parallel pilot prototype development (6-10 week sprint)
5. Coordinate validation between dynamical and neurosymbolic approaches

---

**Document prepared**: November 11, 2025
**Author**: AI Moral Dynamics Research Team
**Status**: Conceptual framework for integration review
**License**: CC BY 4.0
