<!--
  OMF SKILL TEMPLATE
  ─────────────────────
  Copy this file to skills/<your-skill-name>/SKILL.md and fill in every
  placeholder marked with < >. Delete these HTML comments before submitting.

  Authoring rules (see AGENTS.md for full details):
  • description drives triggering — include concrete trigger phrases
  • SKILL.md body ≤ 500 lines / 5 000 tokens; move deep detail to references/
  • Tell the agent WHEN to load each references/ file, not just that they exist
  • Specify a tool or sequence when the method, authorization, or artifact contract requires it
  • Gotchas must be in SKILL.md, not buried in references/
  • Every skill needs evals.json (≥3 should-trigger + ≥3 should-not-trigger)
-->

---

name: <kebab-case-name> # must match the folder name exactly
description: |
<One sentence summary of the concrete task this skill performs.>

Use this skill when <specific scenario — e.g., "you have model code and need
publication-ready ODD+2 documentation" — not just "you need documentation">.
Triggers: "<phrase 1>", "<phrase 2>", "<phrase 3>".

Expected output: <specific deliverables — e.g., "Markdown ODD sections,
23-point checklist report, and completion percentage">.
license: MIT

# compatibility: <e.g., "Python 3.10+, Git repository required">

metadata:
omf-stewardship: stewardship.yaml

---

# <Skill Display Name>

## When to Use This Skill

Use this skill when:

- <Concrete scenario 1 — who has what and needs what>
- <Concrete scenario 2>
- <Concrete scenario 3>

Do **not** use this skill when: <brief anti-use note if the boundary is non-obvious>.

## Skill Contract

- **Activation:** <user intent that activates the skill and adjacent intent that does not>
- **Authority:** <decisions this skill may make or revise>
- **Preconditions:** <required inputs, decisions, permissions, or capabilities>
- **Effects:** <what this skill may create, modify, execute, publish, or recommend>
- **Invariants:** <commitments this skill must preserve>
- **Outputs:** <deliverables and applicable artifact contracts>
- **Handoffs:** <target, reason, evidence passed, and stop/continue behavior>
- **Completion:** <conditions required before reporting success>
- **Failure:** <behavior for missing, conflicting, stale, or unverifiable information>
- **Provenance:** <material activities and outputs that require lineage records>
- **Skill identity:** Capture the executed copy before edits. Record the exact matching Git revision when known and the full `sha256-manifest-v1` subject digest in `content_hash`. Verify `stewardship.yaml` against included paths, file bytes and aggregate digest. Recompute for local changes. Use `unknown` for unverifiable values. A `SKILL.md` hash identifies only that input. Preserve earlier agent identities when revisions change.
- **Commits:** Before a commit that could affect scientific claims, present its changes, affected claims, evidence, uncertainty, and full message; request approval of that specific commit and wait. Review one commit at a time. Wording approval alone is insufficient; prior approval covers only unchanged reviewed changes and message. Routine meaning-preserving commits still need authorization but no scientific gate. Prefer native approve/revise/defer choices with free-text feedback; otherwise use plain text. Defaults or silence are not approval. List actual contributing OMF skills in `OMF-Skills` and other contributing skills in `Agent-Skills`, using comma-separated names and omitting empty trailers. Preserve legitimate `Co-authored-by` attribution. Keep exact executed revisions and ownership in provenance; do not duplicate Git history. This rule does not itself authorize a commit.

## Key Inputs

Gather these before starting:

- **<Input 1>** — <type, format, where to find it>
- **<Input 2>** — <type, format>
- **Optional:** <input that improves output quality but is not required>

## Method

<!--
  State the domain decision the agent needs to make and the evidence it needs.
  Order steps where an input, scientific decision, or permission must come first.
  Use the Completion field above to say how a reader can check the finished artifact.
-->

<Describe the methodological choices for this task and what makes an approach appropriate.>

<Where an intermediate check is needed, name what depends on its result and what to do if it fails.>

<!-- For batch or destructive steps, use plan → validate → execute: -->
<!-- 1. Generate a plan file listing all actions. -->
<!-- 2. Validate the plan against the source of truth. -->
<!-- 3. Only execute after validation passes. -->

## ⚠️ Gotchas

<!--
  List concrete, non-obvious corrections — things the agent WILL get wrong without
  being told. Generic advice ("handle errors") is not a gotcha.
  Add an entry every time you have to correct the agent mid-task.
-->

- **<Specific trap>:** <Correction — what to do instead and why.>
- **<Another trap>:** <Correction.>

## Templates & Resources

<!--
  Reference bundled files with explicit load conditions.
  "Read X when Y" beats "see references/ for details."
-->

- Read `references/<CHECKLIST>.md` when validating output against the standard.
- Use `assets/<TEMPLATE>.md` as the skeleton for the primary output artifact.
- Run `scripts/<validate>.py` when <artifact is ready> to check <named criterion>.

## Example

**Input:** <one-line description of a realistic minimal input>

**Output:** <one-line description of what the skill produces>

```text
<Short concrete snippet — a few lines of input code, config, or output
that makes the expected behavior concrete. Replace or extend this example
with something real when refining the skill.>
```

---

<!--
  CHECKLIST — delete this section before submitting a PR
  ──────────────────────────────────────────────────────
  □ Folder name matches name: field exactly
  □ description has ≥2 trigger phrases and lists expected output
  □ SKILL.md body ≤ 500 lines
  □ references/ files have explicit load conditions (not just "see references/")
  □ Gotchas section has ≥1 entry from real execution
  □ assets/ and scripts/ referenced are actually present in the skill folder
  □ Skill contract defines activation, authority, preconditions, effects, invariants,
    outputs, handoffs, completion, failure, and provenance
  □ stewardship.yaml validates and its subject manifest includes all execution content
  □ evals.json has ≥3 should-trigger + ≥3 should-not-trigger cases
  □ Evaluation reports identify conditions and limitations without implying scientific surety
  □ No hardcoded paths, API keys, or personal settings
  □ Tested against ≥5 should-trigger prompts in a real coding agent session
  See CONTRIBUTING.md and docs/VALIDATION.md for full submission requirements.
-->
