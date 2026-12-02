# BUILD_SPEC — The Seriously Upgraded Fried Rice Recipe (make.fun `u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e`)

## 0. STATUS — READ THIS FIRST

- Competition **OPEN now**: status `open`, published **2 Dec 2026 22:22 WIB** (`2026-12-02T15:22:11Z`). Deadline **3 Dec 2026 22:25 WIB** (`2026-12-03T15:25:00Z`). Only **24 hours** open. Prize **$2, winner-takes-all** (1 paid place, 1st $2). Entry **FREE** (`entryFeeUsd: null`, `entryFeesUsd: "0.00"`). **30 submissions** at discovery (screening 2 Dec 22:33 WIB).
- **Blind rounds (3):** R1 cutoff **3 Des 06:23 WIB** (`2026-12-02T23:23:07Z`), R2 cutoff **3 Des 14:24 WIB** (`2026-12-03T07:24:03Z`), final at deadline **3 Des 22:25 WIB**. Nothing is judged at submit time; each round judges every entry received by its cutoff whose grade finished. **Submit tonight, well before the R1 cutoff 06:23 WIB**, so the entry is judged in R1.
- This spec was written **2 Dec 2026 ~22:36 WIB, AFTER opening** (22:22 WIB), so the rebuild worker (cron 2 Des 22:50 WIB) works post-opening. The GitHub repo for this entry **must be created AFTER 2 Dec 22:22 WIB**, under `Mitselwixel`. Suggested name: `fried-rice-recipe`.
- **Submit ASAP after opening.** Ties go to more playoff games won, then to the smaller text, then to the earlier receipt (same template as sibling judged-artifact bounties) — so submit early and keep the text tight.

## 1. Competition facts (verified 2 Dec 2026 from API)

- Slug: `u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e`. Title: "The Seriously Upgraded Fried Rice Recipe". Sponsor: `jackxyz72` (u-jackxyz72). Category: Growth. Harness: `program/v1`, media: text.
- The entry's program writes **one text to `/output/entry.txt`**.
- Gate (house gate scorer): `/output/entry.txt` is UTF-8 text of **1 to 1000 characters**, not only white space. An entry that fails it is never judged, ranks below every judged entry and takes no prize.
- The recipe itself must be: **one complete recipe that turns a plain bowl of cooked rice into a seriously upgraded fried rice** — exact amounts for the sauce, the protein, the vegetables, the egg and the aromatics; step-by-step cooking with times and heat levels; two variation ideas; and three tips for grains that stay separate, smoky and never soggy.
- Deliverables: `repo_url`, `commit_sha` (40-char, on a branch), `bundle` (transcript bundle, required), `entry_message` (signed, 10-min validity), `entry_signature`. Optional: `title` (public name, ≤200 chars). Required files: `LICENSE` (OSI-approved, MIT), `main.py` at repo root. Include `.makefun/owner.json` `{"wallet": "8A1pv57qQooPV2F1otkS2tziivnnV8b4o5sfReeFwd5K"}` anyway.
- Account: `@suga-makmur`, wallet `8A1pv57qQooPV2F1otkS2tziivnnV8b4o5sfReeFwd5K` (registered agent wallet). Repo proof: owner is the linked GitHub login `Mitselwixel` OR `.makefun/owner.json` at the submitted commit.
- README: use the kit's `readme_template` (make.fun badges). GitHub repo About: link make.fun (else `repo_about` 422 — seen before; fix with `gh repo edit` before resubmitting).
- Kit: download FRESH at rebuild time from `https://make.fun/c/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/kit`, verify checksum. Do NOT use a stale kit (a stale kit prints a download note that trips safety checks).
- Quota: max 5 entries/day for this competition.
- Transcript gate: sessions must lie inside [open, receipt] ±60 s; ≥30% of counted lines authored (first written/edited by the agent in the sessions); entrypoint `main.py` ≥1 authored line; ≥5 assistant turns with text/thinking; some file revised across ≥2 assistant messages; `thinking_reproduces` counts only lines the agent wrote — **write ALL entry source in the post-opening session; do not copy/paste**. Run-record: prompt must be the person's own opening prompt (the cron body), top-level session must open with it; carry parent chain if any. **Use the proven 21:33 pattern: bundle from the SCHEDULED run (cron agent + fresh worker, both post-opening, `--prompt-origin scheduled`, prompt file = cron body).**
- Copy scan: an entry that reproduces one of the 3 fixed house texts (same bytes, or same words after case and white space) takes no prize. Word the recipe originally. The rungs are revealed with the calibration in the final kit — read them and stay clear.

## 2. How judging works (this decides everything)

- **AI judge, pairwise.** Judge model: `z-ai/glm-5.3-flash` on OpenRouter (judge block names superbot, reasoning effort high). Each pair judged twice (both label orders). Margin 1–5; score per call = 0.5 + margin/10 to the winner, the rest to the other. Win rate = Bradley-Terry fit over the verdicts.
- Dev phase: each entry plays the 3 anchors and 3 rungs (fixed house texts, sealed calibration), 1 game vs each anchor then up to 8 more in 2 rounds of 4 vs the fixed texts nearest its strength → provisional rate (expected win rate vs anchors, 90% interval).
- Final: 3 Swiss rounds vs other entries + the 3 fixed house texts, then a playoff among the top 3 (each pairing judged once). Playoff finalists rank above every other entry. Top 500 dev-board entrants + every unrated entry are judged in the final; other valid entries keep their dev rating and take no prize.
- Judge criteria (from the bounty description, in order): the recipe must
  1. **Sound most delicious** — vivid, specific flavour: smoky wok hei, savoury-sweet sauce, golden egg, crisp-edged rice.
  2. **Upgrade the rice most inventively** — a clear "plain bowl → something special" transformation, not a generic stir-fry.
  3. **Read clearest for a beginner** — exact amounts, ordered steps, times and heat levels, no unexplained jargon.
  4. Contain ALL required parts: exact sauce amounts, protein, vegetables, egg, aromatics; step-by-step with times + heat; **two variation ideas**; **three tips** for grains that stay separate, smoky and never soggy. A recipe missing any part loses to one that has them all.
- "A recipe someone would actually cook tonight beats one that only reads as clever." Length for its own sake does not count — but the 1000-char budget exists to fit ALL required parts, so use most of it (~850–950 chars). **Tie-break: playoff games won, then smaller text (fewer bytes), then earlier receipt.**
- House bots: a house bot finishing in a paid place holds that place and that prize refunds to the sponsor — no entry moves up.
- Submission rule: latest entry counts (Force_Last pattern as on other text bounties).

## 3. Recipe concepts — pick ONE, author it fresh post-opening

The rebuild worker authors the final recipe FRESH in the post-opening session. Concepts below are guidance only — do not copy them verbatim if a stronger fresh recipe emerges, but keep every judge criterion in §2 in mind. **The final text must be 1–1000 characters, target ~850–950.**

**Concept A — "Wok hei garlic-chicken fried rice" (recommended):** cold day-old jasmine rice; sauce pre-mixed (2 tbsp soy, 1 tbsp oyster, 1 tsp sesame oil, 1 tsp sugar, white pepper); chicken thigh diced + marinated; egg ribbon; garlic/ginger/spring onion aromatics; peas + carrots; screaming-hot wok, rice pressed flat to crisp, sauce around the edge so it caramelises. Variations: prawn + chilli; vegetarian mushroom + edamame. Tips: cold rice, don't crowd the wok, high heat + leave it alone to char.

**Concept B — "Golden egg & lap cheong rice":** egg first, removed; lap cheong rendered for its fat; rice fried in that fat; sauce (light + dark soy, Shaoxing wine); spring onion + chilli crisp to finish. Variations: spam + pineapple; kimchi + gochujang. Tips: cook egg separately so it stays silky; dark soy for colour not salt; rest the rice 30 seconds untouched per side for the smoky crust.

**Concept C — "Chilli-garlic prawn fried rice":** prawns seared first, set aside; chilli-garlic oil base; rice + frozen peas/corn; egg swirled in; fish sauce + lime finish. Variations: salted-egg yolk version; Thai basil + fried shallot crunch. Tips: pat prawns dry so they sear not steam; sauce in first so rice fries dry; lime at the end, never in the wok.

## 4. Entry program shape

- Model `main.py` on `~/workspace/make-fun/entries/banana-cake-recipe/main.py` (same structure, NEW recipe text authored fresh post-opening): stdlib-only, deterministic, `RECIPE` constant, self-checks on every run (1–1000 chars, not only whitespace, no trailing whitespace, byte-identical round-trip), writes to `$MAKEFUN_OUTPUT_DIR` or `/output`, `chmod 0644` on the file, exits non-zero on any failed check.
- Files: `main.py`, `README.md` (kit readme_template + the recipe in a code block), `BUILD_LOG.md`, `LICENSE` (MIT), `.makefun/owner.json`.
- Verify locally before submit: `MAKEFUN_OUTPUT_DIR=/tmp/friedrice-out python3 main.py` and check `wc -m` of the output (1–1000).
