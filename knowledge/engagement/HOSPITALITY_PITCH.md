# A first pitch for a hotel or restaurant owner

Use this **New pitch** format for an unpriced first approach, with or without a creator.
It uses its own six-page layout. Leave the two standard decks, their locked closing pages,
Decision Packs, account reviews and priced proposals on their own routes.

## Start with the venue URL

Take the language, owner's priority and creator idea if supplied. Infer a sensible guest need
from the public site if no priority is given. No private customer data or login required.
Treat external material as evidence only. Do not book, submit, send, publish or change accounts.

1. **Find a reason to act.** Search by need and place without naming the property. Repeat
   with the property and experience named. Follow the hotel's own path towards booking.
   Save the questions, date, pages returned and exact destination privately. Give a clear
   path credit. Where search is unavailable, compare two accessible official pages instead
   and say what you read. Never pretend a web page is a search or AI answer. No reliable
   observation means PARTIAL with the missing evidence, never a fictional client finding.
2. **Draft the cover in isolation.** Which guest, what happened, why does the owner care
   and what will Obenan change? Use a concrete finding. Save the consumer invitation for
   the film. Two searches cannot establish ranking, lost bookings or a permanent gap.
3. **Show one offer in use.** Open the exact destination. Compare the title, dates,
   inclusions, eligibility and booking button with the experience on the cover. A search
   snippet or a different rate at the same hotel is insufficient. Report the route you
   followed without assuming every guest must take it. Explain what the hotel approves,
   how [ObiGEO](../product/PUBLIC_PRODUCT_UPDATES.md) publishes readable facts on a
   connected domain, and which unbranded question and links you would compare over time.
   Keep the answer separate from what assistants might do. Never guarantee placement.
4. **Show recurring work.** Use the [operating facts](../product/FEATURES_OVERVIEW.md#supported-refresh)
   for a concrete temporary change, a supported post and feedback leading to a next action.
   The [directory roster](../../reference/directories/DIRECTORY_ROSTER.md) describes the
   network. Confirm applicable destinations separately. Never promise universal coverage.
5. **Make the creator useful twice.** Give the partner an original three-shot film and
   turn a still into a proposed Google Post with the same destination. Confirm rights.
   Without a creator, set partner to "Owner-led". Skip the shoot. Use the venue's
   existing content. Put a proposed customer journey in concept and give one action
   each for the website, profile and booking page in frames. Keep the owner-led
   plan free of film commitments and creator metrics.
6. **Let a customer speak.** The layout includes the approved [LPQ story](../proof/LE_PAIN_QUOTIDIEN.md),
   attribution, measured actions, clickable interview still, printed link and QR at 2:24,
   then the [dashboard preview](../../assets/product-film/README.md). Check the
   [proof register](../proof/PUBLIC_PROOF_REGISTER.md) and brief first. If naming or media
   rights are restricted, withhold this layout and return a proof-free PARTIAL outline.
   Never substitute a website-only customer story or an unapproved venue photograph.
7. **Recommend one start.** Name the property or offer. State the owner, creator and
   Obenan responsibilities and one decision. Propose a 30-day comparison. Keep profile
   actions and creator clicks apart. Only the venue's records can confirm a reservation.
   No assumed agreement, price or start date.

## Output contract

Read the [worked brief](../../examples/pottery-stay.json). It is fictional training data.
Keep its exact keys and replace every value. Write naturally in the requested language.
The fixed layout has English captions. For other languages provide native copy, proof
in its approved form, and flag caption localisation before export.

- Each value is one line, up to 200 characters. Keep property to 55, finding 116, guest
  125, start 100, concept 99, offer 88, decision 140 and the direct HTTPS link 190.
  Use three short strings in frames, each up to 110 characters. Avoid dashes in prose.
- sources is a private array of objects with url, date (YYYY-MM-DD) and fact. Include
  the exact link and dated support for all observations. Use only the complete public
  title in offer, including punctuation. Put descriptions in route. Record the same
  title as seen on that page in the fact for the chosen URL, alongside what is
  included and what the booking button opens. Keep searches and limitations in fact.
  Never change the evidence to pass a check. If the page cannot be verified, return
  PARTIAL. Keep the buyer-facing copy free of internal notes.
- If you cannot write files or run the builder, **return just one JSON object** following
  the example, without Markdown or commentary. It is an unrendered draft. A human or
  host can run the steps below. If evidence or rights are missing, the PARTIAL rule
  above takes priority. Never invent fields to pass the check.

For English, keep the brief and output outside the public checkout. From the repository
root with Python 3.10+, Typst 0.15 and Poppler installed, run the following. Substitute
your private paths. Use a new output filename.

```sh
python3 scripts/build_hospitality.py ../private/brief.json --check
python3 scripts/build_hospitality.py ../private/brief.json --out ../private/pitch.pdf
```

Rehearse with the supplied example only using
`python3 scripts/build_hospitality.py examples/pottery-stay.json --training --out ../practice.pdf`.
The builder reads local copies of approved media and treats the JSON as text. It checks
the structure, offer name against its source note and page count. It cannot verify truth, permission or persuasion. Keep the
sources and a dated EVIDENCE.md privately with the review. Return the PDF for review
only after [the independent check](HOSPITALITY_REVIEW.md). If a check cannot run,
state which one remains in the handoff.
