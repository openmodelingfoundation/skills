# Agent Skills Creation Reference

This document defines the design standard for Agent Skills within the OMF repository.

---

## Part 1: Agent Skills Fundamentals

### The Core Model

A skill is a self-contained unit of domain-specific procedure.

- **Structure**: `folder` $\rightarrow$ `SKILL.md` (instructions) + optional `references/` (knowledge), `scripts/` (logic), and `assets/` (templates).
- **Loading**: Progressive disclosure. Discovery (name/description) $\rightarrow$ Activation (`SKILL.md`) $\rightarrow$ On-demand (resources).

### Description & Activation

Optimize for user intent, not keywords.

- **Goal-Oriented**: Describe what the user is trying to accomplish and the expected outcome.
- **Concise**: Keep activation text specific but brief.
- **Example**: Prefer _"Use when a user wants to document a computational model"_ over _"Triggers: document model, generate ODD."_

### Output Contracts

Every skill must define a predictable contract:

- **Inputs/Outputs**: Clear requirements and expected deliverables.
- **Success/Failure**: Explicit criteria for a "complete" task and conditions that trigger failure.
- **Structure**: Use structured outputs (JSON/YAML) when the result is consumed by downstream skills.

### Skill Interface Contracts

Every skill must expose a compact operational contract covering:

- **Activation boundary**: when the skill should and should not run.
- **Decision authority**: which methodological or operational decisions it may make or revise.
- **Inputs and preconditions**: what it requires and how it handles missing or conflicting inputs.
- **Permitted effects**: what it may create, modify, execute, publish, or only recommend.
- **Invariants**: commitments it must preserve while acting.
- **Outputs and completion**: promised deliverables and the conditions for claiming completion.
- **Handoffs and failure behavior**: when to route, what evidence to pass, and whether to stop or continue.
- **Provenance obligations**: which activities and outputs require a traceable record.

Use `docs/skill-contracts.md` for the shared vocabulary. Keep the independently useful operational subset in each `SKILL.md`; do not repeat the repository-wide explanation in every skill.

Frontmatter metadata must point to the portable stewardship record with
`omf-stewardship: stewardship.yaml`. Put mutable maintenance, stability,
review, evaluation, and guidance-provenance state in that record rather than
duplicating it in activation context. Follow
`docs/skill-stewardship-contract.md` and update the subject manifest whenever
behavior-affecting skill content changes.

### Artifact Authority

Artifact ownership defines methodological authority, not exclusive write access. The owning skill defines an artifact's purpose, structure, invariants, and acceptance criteria and resolves conflicting changes. A contributing skill may modify only the fields or sections named in the artifact contract. A consuming skill may read and reference the artifact but does not modify it.

Every shared artifact contract should identify:

- the owning skill;
- permitted contributors and the scope of their changes;
- protected decisions contributors must not reinterpret;
- the conditions that require routing a proposed change to the owner.

Any skill may flag contradictory or stale content. It should not silently correct content outside its contribution scope. Explicit user direction may authorize an exceptional change, but the agent should preserve provenance and report the contract exception.

Use `docs/artifact-contracts.md` as the repository-wide registry. Keep the operational subset needed by an independently installed skill in that skill's `SKILL.md`.

### Provenance for Skill-Produced Artifacts

Treat a skill as a versioned provenance agent. For each material creation or revision under `omf-artifacts/`, record:

- the artifact and activity identifiers;
- the artifact's contract authority and the skills that actually participated;
- repository source, release version when available, and matching Git revision and verified whole-skill digest when available;
- input artifacts, templates, software, datasets, and methodological sources used;
- consequential decisions and their rationale;
- creation or revision time and review status;
- user-authorized contract exceptions;
- relations to upstream, derived, superseded, or invalidated artifacts.

Use `omf-artifacts/fair/provenance-manifest.json` as the canonical project-level lineage record. Model material revisions as immutable entities and activities: retain a stable logical ID, issue a new revision ID, and link the new revision to its predecessor. Treat the manifest append as part of the transaction it records, not a recursively separate material change. Record artifact contract authority separately from agents that actually participated. Do not store raw prompts, hidden reasoning, secrets, or unnecessary personal data. Record a normalized activity summary, explicit parameters, evidence, decisions, sensitivity, and redaction status instead. Use `unknown` rather than inventing unavailable identity or runtime values.

Skill identity follows the repository release when installed from a release. Follow [executed skill identity](skill-contracts.md#recording-the-executed-skill). Include the portable identity rule from the skill template. Preserve verified whole-skill digests separately from file hashes and initialize manifests without sample records. The manifest schema is owned by `fair`; other skills may append conforming evidence for artifacts they create or revise.

Every independently installed skill must retain the operational commit rule: request explicit approval of every consequential commit capable of affecting scientific claims, presenting its changes, scientific implications, and complete message before committing. Message approval alone is insufficient; routine meaning-preserving commits need no scientific gate. Use compact `OMF-Skills` and `Agent-Skills` trailers for actual contributing OMF and other skills respectively; omit empty trailers and retain exact executed revisions in provenance records. Follow `docs/skill-contracts.md` under Commit provenance and message review. Keep artifact ownership in the manifest and avoid duplicating Git history. Prefer native choices plus free-text feedback when available, with a plain-text fallback for other agents; no default or silence constitutes approval.

### Evaluation

Evaluation gathers scoped evidence about observed skill behavior; it does not
verify universal quality or scientific correctness. Agent behavior depends on
the model, runtime, grader, prompts, artifacts, and context, and the available
evaluation methods remain a dark art that may never be fully vettable.

- **A/B Testing**: Run identical realistic prompts with and without the skill.
- **Metrics**: Compare satisfaction of named criteria, efficiency (steps taken), and observed failure modes.
- **Concrete Triggers**: Test with realistic user phrasing, including "near-miss" cases that should NOT trigger the skill.
- **Evidence scope**: Grade the agent's behavior and task outputs, including any
  artifacts it creates. Keep evidence about the evaluated skill in evaluation
  results and stewardship records; do not reuse it as evidence about the
  scientific model, dataset, workflow, or other task artifact. Likewise,
  evidence about a task artifact does not establish that the skill is reliable.
- **Calibrated reporting**: Record the exact conditions, observations,
  limitations, and unresolved uncertainty. Never turn a passing case, aggregate
  score, review, or recent date into a guarantee or certification.

---

## Part 2: OMF Design Philosophy

### The Golden Rule: Add Only What the Agent Lacks

Do not waste context on generic knowledge.

- **Encode**: Expert workflows, community standards, non-obvious pitfalls, and methodological tradeoffs.
- **Exclude**: General software engineering or common modeling advice that foundation models already handle reliably.
- **Removal criterion**: Test whether the models community members use still meet the scientific criteria without the instruction.

### Design Philosophy Sources

Zeng et al. (2026) compared Freehand, a harness that gives the model more control over its workflow, tool use, and context, with first-party agent harnesses. Across 11 frontier model–benchmark settings, Freehand scored 5.1 percentage points higher on average at 49% lower mean cost per task. The first-party harnesses scored higher for all three lower-tier models tested on Terminal-Bench 4. [_Freehand: The Bitter Lesson Comes to Agent Harnesses_ (arXiv:2612.02442v1), §§ 4–5](https://arxiv.org/html/2612.02442v1#S4).

The experiments compare harnesses, so the implication for OMF skill authoring is a hypothesis to test. Use the existing with-skill and without-skill evaluations on representative tasks and supported model and runtime combinations. When a skill adds value, compare it with a leaner version that preserves the same methodological criteria. Keep community standards, reviewable evidence, and provenance requirements explicit. Let the agent choose the tool, sequence, and level of detail wherever those choices can vary without compromising the scientific criteria. Retain procedural guidance where the evaluations show it prevents recurring errors, and revisit it as models improve.

Lance Martin (2026) reports that, on a toy support-desk benchmark using Claude Opus 5.5, requiring a reviewer for every tool call increased cost per ticket by about 89% without improving accuracy. For OMF, this suggests testing whether a checkpoint catches an error that matters to the researcher. [_Unhobbling agent harnesses_, December 8, 2026](https://claude.dev/blog/unhobbling-agent-harnesses/).

For example, a researcher must resolve a disputed model assumption before implementation can depend on it. A routine documentation edit can be checked on completion against its source. If a check fails, identify the discrepancy so the agent can correct it within the authorized scope. Where a runtime imposes time, cost or tool limits, give the agent the actual limits it can act on.

O’Brien et al. (2026) describe how they checked agent-written code for `hoosier_model`, a seasonal forecasting model. They compared ported components with the original implementations on identical inputs and tested new dynamics against analytical solutions or community benchmarks. A hindcast exposed an error at a different level: the coupled model passed the top and bottom atmospheric interfaces to its radiation component in reverse order. For OMF implementation and review skills, this case illustrates why a verification request should name both the behavior under test and the level at which an error would be observable. [O’Brien et al., _hoosier_model_, arXiv:2612.11637v1, §2](https://arxiv.org/html/2612.11637v1#S2).

### Designing for the models researchers can access

Write the core instructions so a researcher can use them on a departmental open-weight deployment, a smaller model, or a personally funded service. State the evidence the task requires in plain text. Keep vendor-specific commands optional. If a model repeatedly misses a decision, try one worked example at the point of need. For instance, show how a data dictionary records an undocumented missing-value code as unknown. Compare the result on each available model before removing or expanding that support.

The `hoosier_model` team used paid coding agents during development, but researchers can build and run the scientific model without an LLM. For OMF, a practical handoff is a command, identified inputs and an expected result that a colleague can use to repeat a check after losing access to the original agent. [O’Brien et al., §4, discussion of access](https://arxiv.org/html/2612.11637v1#S4).

Count input and output tokens across all calls for the same task, including retries and delegated work. Compare variants within each model and report completion and criterion failures alongside usage. This helps maintainers see when one extra sentence saves a second attempt or when repeated context consumes a researcher's quota. Record known charges or allocation use where available. For ecological comparisons, use measured energy with its scope (such as GPU or whole node). Energy per token varies with the hardware and serving configuration. [Niu et al., _TokenPowerBench_](https://arxiv.org/abs/2512.03024).

### Externalize Consequential Reasoning

Transparency is a requirement, not an option. Skills must prevent "silent" scientific decisions.

- **Provenance**: Surface all consequential analytical choices (method selection, assumptions, priors).
- **Justification**: Require the agent to explain _why_ a specific path was taken based on encoded standards.
- **Intermediate Artifacts**: Emit staging artifacts (e.g., inferred assumptions list) for user review before finalization.

### Composability & Scope Discipline

Prefer many small, specialized skills over few comprehensive ones.

- **One Responsibility**: Each skill owns a single methodological step.
- **Predictability**: Minimal hidden state; clear input $\rightarrow$ clear output.
- **Routing over Expansion**: Favor routing over expanding a skill's scope. If a concern belongs to another skill, route the user to it instead of duplicating guidance.

### Architectural Rule: Favor Routing

Do not build "God-skills." When a workflow spans multiple domains:

1. Identify the specialist skill for the sub-task.
2. Apply the specialist's contract or hand off the work with the evidence it needs. A single agent can use several skills. Use a separate reviewer when the task calls for independent judgment.
3. Maintain a clean boundary between orchestration and execution.

---

## Design Mantra

**Encode how experienced practitioners make, justify, document, and communicate consequential decisions while minimizing context cost.**
