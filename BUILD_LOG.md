# BUILD_LOG — Garlic-Chicken Fried Rice

## What was built

Entry for make.fun bounty "The Seriously Upgraded Fried Rice Recipe"
(slug `u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e`, $2,
winner-takes-all, free). Built fresh in a post-opening session on
2 Dec 2026, ~22:51 WIB (bounty opened 2 Dec 2026 22:22 WIB), from
`BUILD_SPEC.md` alone — no earlier entry files were read or copied.

- `main.py` — stdlib-only, deterministic. Writes the recipe to
  `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output`), mode 0644.
  Self-checks on every run: valid UTF-8, 1-1000 characters, not only
  whitespace, no trailing whitespace, byte-identical round-trip;
  exits non-zero if any check fails.
- `README.md` — kit `readme_template` badges (bounty, rank, reward),
  recipe quoted in full, Run section.
- `LICENSE` — MIT.
- `.makefun/owner.json` — wallet
  `8A1pv57qQooPV2F1otkS2tziivnnV8b4o5sfReeFwd5K`.

Recipe: 949 characters. Smoky garlic-chicken fried rice (Concept A):
3 cups cold day-old jasmine rice; sauce pre-mixed (2 tbsp soy,
1 tbsp oyster sauce, 1 tsp sesame oil, 1 tsp sugar, 1/2 tsp white
pepper); 200 g chicken thigh marinated in soy + cornstarch; 2 eggs
scrambled separately; garlic/ginger/spring onion aromatics; frozen
peas and carrots; screaming-hot wok, rice pressed flat and left still
to crisp and smoke; sauce poured around the edge so it caramelises.
Two variations (prawns + chilli flakes; mushroom + edamame veggie)
and three tips (cold rice only; never crowd the wok; max heat, let
the rice sit still to catch the char).

## Revision (2 Dec 2026, ~22:53 WIB) — beginner clarity

Real revision made by edit to `main.py` (and the matching README
quote): the vegetables are now "1 cup frozen peas and carrots" — a
beginner buys frozen peas and carrots, and frozen veg goes straight
into the wok with no prep, so naming it removes a guess. No amounts
or steps changed; all required elements intact (exact sauce, protein,
vegetables, egg, aromatics; times + heat; two variations; three
tips). Re-ran: `MAKEFUN_OUTPUT_DIR=/tmp/friedrice-out python3
main.py` — exit 0, `entry.txt`: 949 characters (was 942), UTF-8
valid, no trailing whitespace, byte-identical round-trip. PASS.

## Local check

`MAKEFUN_OUTPUT_DIR=/tmp/friedrice-out python3 main.py` — exit 0.
`entry.txt`: 949 characters, UTF-8 valid, mode 0644, not only
whitespace, no trailing whitespace, byte-identical round-trip. PASS.
Second run byte-identical. PASS.

## Repo

GitHub repo `Mitselwixel/fried-rice-recipe`, created after the
22:22 WIB opening, About set to make.fun (homepage + `makefun`
topic). Commit pushed; see commit SHA in the submission report.
