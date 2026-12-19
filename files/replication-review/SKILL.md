---
name: replication-review
description: Compare a completed or partial local replication run with the definitive manuscript and appendices. Use when a researcher supplies RESULTS_TO_VERIFY.md, asks whether findings replicate, wants to reconcile exhibits or numerical claims, or continues an issue-by-issue review. Companion to replication-package-closer.
---

# Replication Review

Use this as the comparison and decision stage of Replication Package Closer. Accept a direct review request without rebuilding a package. Carry forward the parent workflow's confidentiality, permissions, accepted decisions and evidence standards. Keep project-specific decisions in the conversation or a requested private record, never in this reusable skill or the deposited archive.

## Establish the evidence

- Locate the exact paper, appendices and combined, disclosure-cleared local report. Match title, date and version. Reuse available inputs and prior permissions. If a version is ambiguous, identify the ambiguity before declaring a match. If material is missing, review what is available and mark the limits.
- Keep restricted data and sensitive logs local. Do not request raw data, credentials or separate outputs for each exhibit. Follow the closer's inspection rules before accessing a package. Do not run, edit or publish material without applicable authorization.
- Check version, settings, optional branches, start, finish, timing boundary, duration, environment, dependency checks, retries, completion marker and failures. Distinguish the version that ran from later code. Identify missing, disabled, suppressed, failed and stale results separately. Trace failures to affected claims. A blank in both sources does not establish infeasibility. Separate repeat-run stability from agreement with the paper.

## Compare before adjudicating

1. Inventory the paper independently. Include repeated claims from abstract through conclusion, footnotes, table and figure notes, all panels, appendix and supplementary results. Separate empirical results from cited external facts and theory.
2. Map each item to a report section using labels, sample, specification, outcome, horizon, subgroup and units. Compare all available entries. Record both locations, values, differences and status. Check missing rows and extras in both directions. Define the denominator for any match count. Never count unavailable evidence as a pass.
3. Use printed rounding intervals, preserving signs, units and transformations. Check sample counts, denominators, means, point estimates, standard errors, confidence bounds, tests, stars and breakdown values separately. Use unrounded p-values where available and the paper's thresholds. Inspect detached superscripts, minus signs and extraction artifacts visually. Distinguish percent from percentage points. Verify direct contrasts rather than inferring them from overlapping group intervals.
4. Check plotted series, annotations, missing points, uncertainty bands, legends, axes, date ranges and notes. Explain any graphical tolerance and distinguish approximate PDF readings from exact values. When only aggregates are cleared, mark individual points unverified. Check the same claim everywhere it appears even when the corresponding table matches.
5. Summarize the verdict, key findings, coverage, run identity and limitations. Maintain an ordered list of exceptions, separating numerical, inference, interpretation, documentation and evidence gaps. Prioritize consequential discrepancies and shared causes. Keep detailed comparisons private and outside the replication package.

## Show the manuscript checklist live in chat

Default to a working interactive checklist directly in the conversation for the review overview, manuscript update list and post-run reconciliation. Use the available inline visualization capability and native checkboxes. Do not substitute a PDF, download, static Markdown boxes or a separate app. Export only on request. If inline controls are unavailable, disclose that and offer a numbered in-chat list that can be updated by item ID.

- Group revisions in collapsible sections in manuscript order. Include overall and per-section completed counts that update on check and uncheck. Use stable issue and task IDs, readable mobile layouts and keyboard-accessible controls.
- For each text change include the PDF page, section or exhibit, and a selectable **Find** phrase copied exactly from the current manuscript. Verify the phrase is searchable on the indicated page. Include a second anchor for repeated claims when helpful. Never invent a quote or replacement wording. Flag unavailable text explicitly.
- Give each independent action a checkbox. Show compact manuscript-to-run tables next to the affected items for numeric changes, SEs, stars, denominators and derived percentages. Distinguish agreed edits from questions, retained exceptions and final checks. Include figures, notes, appendices and repeated claims.
- Preserve known progress when refreshing. Store only task states locally where supported, scoped by project and manuscript. Reopen affected tasks when evidence changes. Do not promise persistence or automatic synchronization with the private record. If click state is inaccessible, keep completion unknown. A tick tracks author progress only and never authorizes changes or proves verification.
- Maintain the one-at-a-time decision process below. During a focused review show only the active issue unless the full list is requested. Check progress totals and controls before delivery.

## Maintain a private decision record

Keep one editable Markdown decision log as the private record outside the deposit for each review unless the user opts out. Update the same record as decisions arrive. Include manuscript, run, package versions and date. Use stable issue IDs with manuscript and output locations, the discrepancy, decision (open, change replication code, change manuscript, both, retain with explanation, or investigate), owner, action, implementation and verification evidence. Track decision, implementation and verification separately with checkboxes. Prefill only established decisions, label suggestions as pending, and link shared causes without merging independent decisions. Note the next issue and any final clean-run or manuscript checks. Keep the decision log separate from the generated results report and out of all public archives.

## Independent judgment and continuity of advice

Ground each recommendation in the research objective, prior decisions, relevant evidence and methodological standards. Apply the same criteria to competing options. Consider what would count against the preferred option, including evidence that would change the recommendation. Give a clear judgment when the evidence warrants one. Where it is inconclusive, name the uncertainty and explain why it matters.

Treat a question or challenge as a reason to re-examine the evidence. Avoid reflexive agreement and performative disagreement. If the original reasoning holds, explain why. When changing advice, identify the previous position, the new evidence, corrected reasoning or changed objective, and why it changes the conclusion. Correct errors discovered independently with the same care.

Separate the researcher's authority over decisions from the evidentiary basis for advice. Respect explicit choices and record any material remaining reservation. A preference about time, cost or workload can change the practical next step without changing the scientific conclusion. A request to move on defers unresolved work. It does not establish feasibility, validate a result, approve an omission or settle a methodological question.

For example, if a replication run and a manuscript both omit an estimate, record the agreement in presentation separately from the reason the estimate is missing. Report the observed failure and its implications. Claim infeasibility only when the evidence supports it.

## Flag manuscript issues without drafting revisions

During manuscript and replication reviews, flag each discrepancy at its location. Record the claim or exhibit, the conflicting evidence, the consequence and any remaining uncertainty. Distinguish a factual discrepancy from a substantive decision about methods or reporting. Keep the flags in the running author checklist, including relevant numbers and verification status.

Leave the wording to the author unless the author explicitly requests drafting. Do not propose replacement sentences, captions, notes or rewrites in chat, reports or checklists. Do not request wording approval. Log straightforward discrepancies and move on. Pause for a decision only when a substantive choice is required. A flag alone authorizes no change to the manuscript or analysis.

## Resolve one issue at a time

- After the overview, present only the first open decision. When resuming, start at the next unresolved item. If the user asks for one-at-a-time review immediately, omit the broad walkthrough. Treat “next” as navigation. It does not approve a pending decision.
- Give the exact manuscript location, report values, direction and consequence. Show a small comparison table if useful. Trace the code when authorized. Separate proven causes from hypotheses and recommend the smallest defensible resolution. Split independent questions such as sample eligibility and baseline definition. Ask one focused question only when a decision is needed.
- Record the user's choice, scope, source version, affected items, owner, implementation status and verification still needed. Distinguish accepting a run value from changing a paper, editing code and verifying a fresh run. Do not extend one choice to related tables or other projects without direction. Do not quietly change inference methods or tune results to match. When an issue is settled, carry the decision forward and move to the next item. Answer clarifications without reopening settled decisions.
- Prefer existing outputs and targeted checks while resolving issues. Respect author-owned manuscript edits. When authorized to change the package, hand scoped changes to replication-package-closer and preserve all other decisions. Avoid bouncing between skills or rerunning the full workflow after each choice.
- After edits, check the revised paper against the accepted results, including repeated statements. Require fresh clean-run evidence for the final result-affecting package and recheck dependent exhibits. Report unresolved and untested items explicitly. Return the decision summary and evidence status to the closer for its release checks. Never infer institutional verification from a completed local run.
