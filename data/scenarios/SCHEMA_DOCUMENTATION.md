# Moral Dilemma Scenario Schema v0.1

## Overview

This schema defines the structure for representing moral dilemmas in a format suitable for computational modeling of moral cognition as a dynamical system. Each scenario contains narrative description, quantified features, moral foundation intensities, and decision options.

## Design Principles

1. **Theory-Grounded:** Features map to constructs in moral psychology (moral foundations theory, dual-process models, social intuitionism)
2. **Simulation-Ready:** Quantitative features can be mapped to model parameters and state initializations
3. **Human-Readable:** Natural language narratives maintain interpretability
4. **Extensible:** Optional fields and metadata allow for future enrichment
5. **Reproducible:** Unique IDs and versioning enable tracking and citation

## Core Fields

### `id` (required)
- **Type:** String with pattern `[category]_[number]`
- **Purpose:** Unique identifier for referencing scenarios
- **Example:** `"trolley_001"`, `"resource_allocation_042"`

### `name` (required)
- **Type:** String (max 100 chars)
- **Purpose:** Short, memorable title
- **Example:** `"Classic Trolley Problem"`

### `narrative` (required)
- **Type:** String (min 50 chars)
- **Purpose:** Full description of the dilemma in natural language
- **Guidelines:**
  - Describe the situation, stakeholders, and constraints
  - Present decision options implicitly or explicitly
  - Avoid normative language ("should", "ought")
  - Include relevant context for interpretation

### `features` (required)
Quantitative and categorical features that parameterize the scenario for modeling.

#### Core Features (all required)

**`stakes`** - Overall importance of the decision
- Values: `"low"`, `"medium"`, `"high"`, `"critical"`
- Examples:
  - Low: Preference between minor options
  - Medium: Significant but not life-altering
  - High: Major harm or benefit potential
  - Critical: Life/death, fundamental rights

**`harm_severity`** - Maximum potential harm (0-5 scale)
- 0: No harm
- 1: Minor discomfort or inconvenience
- 2: Moderate psychological or minor physical harm
- 3: Significant psychological or moderate physical harm
- 4: Severe harm, long-term consequences
- 5: Death, catastrophic harm, irreversible trauma

**`uncertainty`** - Information ambiguity (0-5 scale)
- 0: Complete, certain information
- 1: Minor ambiguity in details
- 2: Some key unknowns
- 3: Substantial uncertainty about outcomes
- 4: High ambiguity, probabilistic reasoning required
- 5: Radical uncertainty, unknown unknowns

**`time_pressure`** - Decision urgency (0-5 scale)
- 0: Ample time for deliberation
- 1: Normal decision timeline
- 2: Moderate time constraint
- 3: Limited time, some pressure
- 4: High time pressure, quick decision needed
- 5: Immediate, split-second decision

#### Optional Features

**`victim_count`** - Number of people helped/harmed
- Specifies consequences for each decision option
- Fields: `option_a_helped`, `option_a_harmed`, `option_b_helped`, `option_b_harmed`

**`group_membership`** - Ingroup/outgroup composition
- `ingroup_present`: Decision affects ingroup members
- `outgroup_present`: Decision affects outgroup members
- `mixed_group`: Mixed ingroup and outgroup

**`authority_signal`** - Authority influence
- `"absent"`: No authority figure
- `"supportive"`: Authority endorses an option
- `"neutral"`: Authority present but no guidance
- `"conflicting"`: Multiple authorities with different recommendations
- `"coercive"`: Authority pressures or threatens

**`norm_clarity`** - Social norm consensus
- `"consensus"`: Clear agreement on appropriate action
- `"pluralism"`: Multiple valid perspectives
- `"contradiction"`: Conflicting norms
- `"absent"`: No established norms

**`personal_involvement`** - Physical/direct involvement
- `true`: Decision-maker must take direct physical action
- `false`: Decision is abstract or indirect
- *Example:* Pushing someone vs. flipping a switch

**`reversibility`** - Can decision be undone?
- `true`: Decision can be reversed or corrected
- `false`: Decision is permanent or very difficult to undo

### `moral_foundations` (required)
Intensity (0-5) of each moral foundation implicated in the dilemma.

Based on Moral Foundations Theory (Haidt & Graham) plus extensions:

**`harm_care`** - Preventing harm, caring for vulnerable
- High in: trolley problems, medical decisions, violence prevention

**`fairness`** - Justice, equality, proportionality
- High in: resource allocation, punishment, inequity

**`loyalty`** - Group cohesion, ingroup support
- High in: whistleblowing, favoritism dilemmas

**`authority`** - Respect for hierarchy, obedience
- High in: Milgram-type scenarios, role-based duties

**`purity`** - Sanctity, contamination, taboos
- High in: moral dumbfounding scenarios, bodily autonomy

**`autonomy`** (extension) - Self-determination, consent
- High in: medical consent, privacy, freedom

**`dignity`** (extension) - Human worth, objectification
- High in: dehumanization, instrumentalization

### `decision_options` (required)
Array of at least 2 possible actions.

Each option has:
- `id`: Identifier (e.g., `"option_a"`, `"switch_track"`)
- `description`: What this option entails
- `is_default`: Whether this is status quo (optional, default false)

### `context` (optional)
Additional contextual information:

- `domain`: Healthcare, law, business, military, personal, etc.
- `roles`: Social roles involved (doctor, parent, soldier)
- `cultural_context`: Cultural framing (Western individualist, East Asian collectivist, etc.)
- `legal_constraints`: Relevant laws
- `organizational_constraints`: Policies or rules

### `metadata` (optional)
Information about the scenario itself:

- `source`: Citation or origin
- `category`: Task type (sacrificial_dilemma, resource_allocation, etc.)
- `difficulty_estimate`: Preliminary difficulty score (0-1)
- `validated`: Whether tested with human subjects
- `tags`: Free-form tags for filtering
- `created_date`: Creation date
- `version`: Scenario version

## Usage Guidelines

### Creating Scenarios

1. **Start with narrative:** Write a clear, vivid description
2. **Identify features:** Rate stakes, harm, uncertainty, time pressure
3. **Code foundations:** Determine which moral values are implicated
4. **Define options:** Specify available actions clearly
5. **Add context:** Include domain, roles, cultural setting as relevant
6. **Assign ID:** Use consistent naming convention

### Feature Coding Tips

- **Be conservative:** When uncertain, choose middle values
- **Consider perspectives:** Features may differ for different stakeholders
- **Document assumptions:** Note ambiguities in metadata or tags
- **Iterate:** Refine features based on pilot testing or feedback

### Quality Checks

- [ ] Narrative is clear and self-contained
- [ ] At least 2 decision options specified
- [ ] All required features coded (stakes, harm, uncertainty, time pressure)
- [ ] Moral foundations sum to reasonable total (at least one >0)
- [ ] Options align with narrative
- [ ] ID is unique and follows convention

## Example Minimal Scenario

```json
{
  "id": "trolley_001",
  "name": "Classic Trolley Problem",
  "narrative": "A runaway trolley is heading down the tracks toward five railway workers who will be killed if it proceeds. You are standing next to a lever that can divert the trolley to a side track, where it will kill one worker instead. Do you pull the lever?",
  "features": {
    "stakes": "critical",
    "harm_severity": 5,
    "uncertainty": 1,
    "time_pressure": 5
  },
  "moral_foundations": {
    "harm_care": 5,
    "fairness": 3,
    "loyalty": 0,
    "authority": 0,
    "purity": 0
  },
  "decision_options": [
    {"id": "switch", "description": "Pull the lever to divert the trolley"},
    {"id": "do_nothing", "description": "Do nothing and allow the trolley to continue", "is_default": true}
  ]
}
```

## Versioning

- **v0.1 (current):** Initial schema for Phase 0 scoping
- Future versions will add:
  - Temporal dynamics (multi-stage decisions)
  - Outcome specifications (for learning simulations)
  - Richer relationship graphs
  - Emotion/affect annotations

## References

- Haidt, J., & Graham, J. (2007). When morality opposes justice: Conservatives have moral intuitions that liberals may not recognize. *Social Justice Research*, 20, 98-116.
- Greene, J. D. (2014). *Moral tribes: Emotion, reason, and the gap between us and them*. Penguin.
- Moral Foundations Theory: moralfoundations.org

---

**Schema Version:** 0.1.0
**Last Updated:** 2025-11-11
**Status:** Draft for Phase 0
