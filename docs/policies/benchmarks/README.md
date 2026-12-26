# Benchmark criteria: purpose and governance

**Version 0.1, draft for discussion.** This document sits above the [validation checklist](validation-checklist.md). It sets out why the criteria exist, the thinking behind them, when they apply, and who maintains them. It was asked for in #153 (2026-12-13). The checklist stays a short, easy-to-follow list; discussion of the nuance belongs here.

## Why this exists

Open Neuromorphic (ONM) shares hardware and software results with a wide audience: talks, posts, comparisons and recommendations. Neuromorphic and edge-AI hardware is hard to compare. Results depend on the whole stack, the workload and how energy is measured, and much of what is published comes from vendors or from groups with a stake in the outcome. Without shared criteria, an output can repeat a number that no reader could check.

The criteria are not meant to rank studies or to label anyone's work as valid or invalid. They make it visible what a reader can check, so the community can say plainly what is known, what is claimed, and what is missing.

## The thinking behind it

- **Checkable, not certified.** Each item asks for something a reader can verify from what a study publishes. A study is described by which items it meets, never by a score.
- **Measurement is a social practice too.** What gets measured, who measures it, and what counts as evidence are choices, made by people with interests. Research on research evaluation and open science (for example Katja Mayer's work; specific references to be added) argues for making those choices explicit, not hiding them behind a single number. The disclosure items (who ran it, who paid, whether the vendor saw it) come from that view.
- **Open by default.** Artefacts, logs and settings are asked for because they let others repeat the work, not as a hurdle. This follows ONM's [Open Definition](../open-definition.md). Where something can't be shared, saying so is itself useful.
- **Proportionate.** A quick community post needs less than a recommendation the organisation puts its name to.

## When the criteria apply

| Output | What is expected |
|---|---|
| ONM's own recommendations, comparisons or rankings | The checklist is applied, and the listing is published with the output. |
| Results presented in ONM talks, blog posts or newsletters | The presenter is asked to fill in the checklist. Gaps are stated; they are not grounds for refusal. |
| Results shared informally in community channels | No requirement. The checklist is offered as a guide. |

The criteria are applied before an output is published, not after a complaint.

## Who maintains it

- **Owner:** the Operations Chair, or someone they delegate, working with the Core Leadership Team as set out in the [Organisational Charter](../../ONM-Organisational-Charter.md).
- **Changes:** proposed by pull request against `docs/policies/benchmarks/` and decided as an operational or policy adjustment under the [Governance Documentation and Decision Workflow](../governance_and_decision_workflow.md). Each change gets a version number and a dated changelog entry in the file it changes.
- **Review:** at least once a year, and whenever a new kind of hardware or workload doesn't fit the checklist.
- **Contributors:** measurement groups, framework teams, vendors and readers can all propose items. Changes proposed by a vendor are labelled as such.

## Status

Draft for discussion in #153 and the pull request that adds this folder. Nothing here is adopted until the Core Leadership Team decides under the workflow above.
