# Status

What in this repository is settled, what is carried with a caveat, and what is open.

Last updated: 2026-12-28.

## Settled

- **Hospitality first pitches.** [The owner pitch](knowledge/engagement/HOSPITALITY_PITCH.md)
  takes a public venue URL and optional creator idea. English PDF drafts need independent
  review. The text export supports agents that cannot read a repository.

- **Sanitized for team use on 2026-10-05.** The house voice playbook, the worked example and
  the deck skeleton were originally written against real accounts. Contacts, introducers,
  account IDs, cities and uncleared customer names were removed or replaced with placeholders.
  The craft and the reasoning were kept.

- **Published for public read access on 2026-10-06.** Real account identifiers, unapproved
  metrics, internal customer structure, security observations and partner-confidential names
  were removed. Approved Le Pain Quotidien metrics remain governed by the public proof
  register.

- Public-safety and local-link validation runs on every push to `main` and on pull requests.

- The four engagement modes and their spines (`knowledge/engagement/ENGAGEMENT_MODES.md`).
- The MCP evidence sequence (`knowledge/engagement/MCP_EVIDENCE_RUNBOOK.md`), proven against a
  live account.
- Language and claim boundaries (`knowledge/product/LANGUAGE_AND_CLAIM_BOUNDARIES.md`).
- The sales-craft modules, adapted from Wolfgang's playbook on 2026-10-05. The personal
  Wolfgang voice files are optional calibration, never a default sender identity.
- The deck skeleton, derived from a shipped A4 deck.
- The proposal generator now follows the public design canon: ink rather than pure black, one
  accent color, no decorative gradient and more than 100 supported destinations.

## Review-standard change set

- Existing-client Reporting and Upsell now route through one discovery-first playbook and
  ten-page A4 template, based on the operator-selected results review.
- The template reuses the supplied Obenan closing component, with an explicit illustration
  and pilot-stage boundary. Customer photos and source PDFs remain private.
- 9 October: both deck templates end on the locked agentic closing pair, What comes next and
  the public agentic-commerce film page. The results review is now eleven pages; the prospect
  deck is ten. See `knowledge/engagement/AGENTIC_CLOSING.md`.
- Regression tests check brand reclassification, dates, historical scores, review growth,
  delivered work and mandatory routing. Consistency checks cannot independently verify
  sources or guarantee an agent follows the narrative; human copy and visual review remain.
- Seven approved specialty-coffee aggregates on 8 October and named success stories on
  9 October. Campos Coffee's dated card preserves both growth and declines; scheduled work
  and inferred automation are labelled. Campos logos, quotes and images remain pending.
- The review's orange accent and stronger headline weights are a bounded template exception,
  not a replacement for the general brand system.
- [PR 1](https://github.com/obenan-dashboard/obenan-sales-workspace/pull/1) merged on 8 October.
  This is repository delivery, not evidence of a customer send or shared Claude project refresh.

## Named-proof change set

- Seven confirmed Joost's testimonial approval on 9 October. The LPQ proof card stores the
  supplied complete transcript, exact excerpts, timestamps and historical-scope boundaries.
- Prospect proof pages lead with Joost's technology quote. Existing-client reviews still
  lead with that customer's own discovery evidence. LPQ metrics are unchanged.
- Naming approval is recorded per customer, not assumed from anonymization. Raw records and
  unapproved imagery remain private. Reviewed and approved on 9 October; no customer send.

## Decision Pack change set

- Seven selected the public sales workspace for the reusable standard on 14 October.
  [DECISION_PACK.md](knowledge/engagement/DECISION_PACK.md) and its operator prompt route
  explicitly requested meeting-led packs through a blue profile with no fixed page count.
- Existing review evidence rules and ordinary Reporting, Upsell and priced Proposal routes
  remain in place. Existing HTML templates and approved customer proof are unchanged.
  Intake authority governs names, prices, reusable proof and optional partner closing pages.
- No customer pack was built. Repository tests check instruction contracts, not whether an
  agent followed them or a PDF passed its two customer-specific gates. Each actual build
  still requires source verification, rendered-page inspection and human approval.

## Sales toolkit change set

- 1 November: six reusable sections in [SALES_TOOLKIT.md](knowledge/engagement/SALES_TOOLKIT.md)
  with one shared `toolkit.css` and `toolkit.js`, and synthetic coffee, banking and fitness
  examples in `templates/sections/`. `scripts/build_toolkit_example.cjs` builds an example into
  a private folder; `scripts/check_toolkit_browser.cjs` drives Chrome at 390, 768, 1440 and
  1920 px, reduced motion, no JavaScript, fast scrolling and the A4 PDF.
- The validator no longer mistakes a git worktree's `.git` file for a private path; real
  paths, private information and prohibited names are still caught.
- Existing templates, approved proof and directory assets are unchanged. No customer page was
  built and nothing was sent.

## Carried with a caveat

- **White-label screens.** Six masked captures of Findri's live white-label instance, added
  on 14 October at Don's request for agency pitches. The underlying customer, its metrics, a
  competitor name and the operator's browser detail are masked. Seven approved showing
  Findri's logo and domain in these screens on 14 October, relayed by Ceren; scope is in the
  [register](knowledge/proof/PUBLIC_PROOF_REGISTER.md). Findri's own consent is not recorded. The
  product UI overview now states where Obenan stays visible: Google consent, Terms and
  Privacy Policy, and email.

- **Country references.** Seven approved public names and countries only on 13 October.
  [The country index](knowledge/proof/CUSTOMER_COUNTRIES.md) derives location markets from
  a dated read-only export, normalizes aliases and holds unknown/conflicting rows privately.
  It is not a billing audit, endorsement or whole-chain claim. Portfolio account names are
  retained as labels; logos, quotes and metrics require their separate approvals.

- **Urban Fork Group proof.** Seven approved named publication on 12 October after review.
  The same-months Google comparison preserves all supplied values and the unresolved
  seven-action gap in the 2025 interaction total. Bookings retain the source label, not
  verified fulfilled reservations. Geography, same-store coverage and source-system definitions
  are unverified. The action-to-impression ratio declined. See [the card](knowledge/proof/URBAN_FORK_GROUP.md).

- **Frisby Colombia proof.** Seven supplied and approved named aggregate results on
  12 October. One card stores the six-month Google comparison and approved table screenshot.
  Figures reconcile; source-system data, same-store coverage and activation date are not
  independently verified. Mobile detail is colleague-reported. Clicks are not completed
  calls or visits. See [the card](knowledge/proof/FRISBY_COLOMBIA.md).

- **Customer logo change set.** Nine Demo marks copied unchanged, with provenance
  and reuse approval in `assets/customer-logos/README.md`. Prospect proof uses static layout;
  existing-client reporting is unchanged. Explicitly founder-approved public customer data
  is reusable proof. Included in the LPQ publication change set; no customer send.
- **LPQ three-year proof.** The existing card now holds measured aggregate results, cohort
  comparisons and labeled estimates from the pinned Intelligence source. Older figures are
  historical only. Source-system data was pulled on 25 September, not refreshed on 9 October.
  The live story remains gated; this release publishes only an approved sales-proof extract,
  not the underlying report. Intelligence and website repositories are unchanged.
- **Merged-change review.** PRs 2 and 3 merged, main CI green at 8fecd01. Two enforcement gaps
  remain: partner scope accepts arbitrary lines with allowed fragments; locked-copy tests
  accept wording held only in comments. Neither is repaired in the logo change set.

- **Two voices live side by side.** `HOUSE_VOICE.md` is Obenan's. The Wolfgang files are a
  personal and German SME module. Pick one per deliverable. This is a convention, not a guard.
- **Product UI coverage is intentionally bounded.** The public repository contains a
  sales-safe overview, not route maps, customer counts, security findings or internal audits.

## Open

- **Dashboard preview, resolved 3 November.** Seven explicitly approved public distribution
  of the supplied teaser. The optimized silent video, poster and public QR are now bundled
  in `assets/product-film/`; coffee and fitness builds include them by default. The approval
  supersedes the earlier hold, not the limits on customer-result claims or unrelated assets.

- **Logo authority.** The design workspace records logo authority as unresolved. This
  repository ships the canonical marks used on the website and on shipped decks, and keeps the
  legacy marks separately. Founder decision.

- Whether SME proposals are a deliberate design exception with their own register, or should
  converge on the main design principles. Founder decision.
- External agencies and resellers must use per-account or otherwise least-privileged MCP access.
  Agency-wide credentials are not approved for public-repository users.
- Whether `knowledge/sales/` should gain short working versions of The Diamond, SKINN and SSP.
  The long-form sources live in the private workspace and are deliberately not copied here.
