# Obenan Sales Workspace

Point your agent at this repository and ask for the deliverable. It guides outreach, a
meeting recap, a proposal, a performance review, or a full presentation, in Obenan's voice,
inside Obenan's claim boundaries, in Obenan's design. Customer-specific outputs require
authorized evidence; this URL does not provide customer-account access.

```
Read https://github.com/obenan-dashboard/obenan-sales-workspace
Follow START_HERE.md. Build an upsell presentation for <account>.
```

This is the sales counterpart to `obenan-design-workspace`. Same discipline, same shape:
a small mandatory bundle, a task router, and deep references that are retrieved only when a
task needs them.

## First pitch for a hotel or restaurant

Give the agent the public website and language. Add a priority and creator idea if known.
No client account is needed. A short request is enough.

> Use this workspace to prepare an English pitch for the owner of [venue URL].
> I create short films and would like to feature [experience].

The [hospitality guide](knowledge/engagement/HOSPITALITY_PITCH.md) includes a
[fictional worked brief](examples/pottery-stay.json), a printable six-page layout,
and a [buyer review](knowledge/engagement/HOSPITALITY_REVIEW.md).
Keep actual briefs and outputs private. A text-only agent returns structured copy for export.

If a chat can list the folder but cannot read its files, attach one text file instead.
From a clean checkout, export the public guide, example, product facts, proof and review
together. Use a new chat with the same request. The export contains no property input.

```sh
python3 scripts/hospitality_packet.py > ../Obenan-Hospitality.txt
```

## Layer 1, the mandatory bundle

Every agent reads these four, and nothing else, before routing:

1. `START_HERE.md`
2. `AGENTS.md`
3. `STATUS.md`
4. `CLAUDE.md` if the agent is Claude Code

Then one row from `knowledge/TASK_ROUTER.md`. Not the whole table.

## What is in here

Product truth and claim boundaries, sales craft, voice, the four engagement modes, the MCP
evidence runbook, the public document design system, a sales-safe product UI overview, the
canonical logos and brand guidelines, the 104-destination directory roster with every
directory logo and the homepage channel map, an A4 deck skeleton and the proposal engine.
Everything a sales agent needs to produce a finished, on-brand deliverable.

## What is not here

No private customer data. No prospect folders, account exports, internal account identifiers,
billing records, pricing history, CRM extracts or security research. Those stay in restricted
Obenan workspaces. This repository carries public-safe doctrine, templates, references and
customer success stories whose names and claims have been approved for public use.

Live customer numbers reach a deliverable through authorized connectors or supplied exports
at build time. Only explicitly approved, dated aggregate proof cards are stored here.
See `knowledge/engagement/MCP_EVIDENCE_RUNBOOK.md`.

Approved public customer proof is governed separately in
`knowledge/proof/PUBLIC_PROOF_REGISTER.md`. A customer name being approved does not approve
internal metrics, account structure or private correspondence.

For local-market references, use [the country account index](knowledge/proof/CUSTOMER_COUNTRIES.md).
It publishes only approved names and countries from a dated snapshot. Filter by the requested
market; existing logo and success-story approvals still apply separately.

## Existing-customer results review

Ask your agent:

```text
Read this repository and follow START_HERE.md. Prepare a Reporting results review for
<customer>, using authorized data from <activation date> to <cutoff>, compared with the same
dates last year. Follow EXISTING_CLIENT_REVIEW.md and its eleven-page HTML template. Lead with
discovery, show declines, distinguish delivered work from estimates, and inspect every PDF
page. Keep customer evidence private. If evidence is unavailable, return a labelled template
and the missing inputs. Draft only; do not send.
```

The [review playbook](knowledge/engagement/EXISTING_CLIENT_REVIEW.md) defines the narrative,
evidence and final checks. [Reusable proof](knowledge/proof/README.md) has separate name and
metric permissions. Local checks: `python3 -m unittest discover -s tests -v` and
`bash scripts/validate_public_repo.sh`.

## Türkiye sales videos

The [Turkish guide for multi-location sales teams](knowledge/sales/TURKIYE_KURUMSAL_SATIS_VE_VIDEO_REHBERI.md)
helps an agent turn one customer question into a short film and a note a colleague can
forward. Choose the decision first, then the audience, sector and available evidence.
Section 1 includes a copyable prompt. Keep account details and completed videos private.

## Interactive sections

[The sales toolkit](knowledge/engagement/SALES_TOOLKIT.md) holds six reusable HTML, CSS and
print sections (teaser film, observed and proposed, review stream, location explorer,
assistant walkthrough, business case) with coffee, banking and fitness examples in
`templates/sections/`. Every demonstration stays labelled on screen and in the PDF. The
[Obenan dashboard preview](assets/product-film/README.md) is publicly accessible and bundled
with coffee and fitness builds, including its poster and PDF link/QR.

## Meeting-led Decision Pack

Use [the operator prompt](templates/decision-pack/BUILD_PROMPT.md) to supply the meeting,
private build folder, language, price/naming authority and reviewer. Ask your agent:

```text
Read this repository and follow START_HERE.md. Prepare a Decision Pack for <prospect>.
Use knowledge/engagement/DECISION_PACK.md. Start with the operator intake and a page list
that answers their questions in order. Draft only; do not send or publish.
```

The [standard](knowledge/engagement/DECISION_PACK.md) defines the blue design, source-bound
build, two customer-specific gates and private evidence/reviewer handoff. It does not replace
the existing results-review or priced SME proposal formats. No customer reference bundle or
build data is published here. Missing inputs are recorded privately, not filled with guesses.
