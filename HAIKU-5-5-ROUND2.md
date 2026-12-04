# Round W on Haiku 5.5, the revised skill (M-AGENT-WEAK-FIXES), 2026-12-04

Branch weak-skill2: the binary of weak-server (adf2be8) with the skill of forge commit d73d599b (step 2 opens with what a model must not leave out; yaml.md names forge_examples examples). One fresh Haiku 5.5 session per prompt, outcome branches weak-skill2-w1..w5. The first round is HAIKU-5-5.md on branch weak-skill.

# Weak-model trial, round 3: revised skill + MCP server (Claude Haiku 5.5)

Branch under test: `weak-skill2` of `mollendorff-ai/forge-agent-trial` (head `b962dc1`, "The forge-modelling skill with M-AGENT-WEAK-FIXES (step 2 names what a model must not leave out; yaml.md names forge_examples' examples)", on top of Forge 10.0.0-rc.40 MCP server). All five sessions are idle and finished; `last_served_model` is `claude-haiku-5-5` for all five. Sessions were created 22:58:08 to 22:58:19 UTC on 2026-12-04 and all ended by 22:59:30.

Each session's transcript was read in full (one page each, `has_more` false).

## W1 job offers (session_01DyUDviUMJYVAEViLB5hUUb)

- **Skill**: loaded (`Skill forge-modelling`) as its first call. **references/yaml.md: not read.**
- **Forge calls, in order**:
  1. `forge_examples {name: "monte-carlo"}`
  2. Write `job_offers.yaml` (scalars + an `exits` table of four outcomes with probabilities; `future_dilution: 0.35` as a plain input)
  3. `forge_calculate` (file)
  4. `forge_sensitivity` vary `inputs.future_dilution`, range `0.2,0.5,0.05`, output `result.b_minus_a_per_year`
  5. `forge_goal_seek` vary `inputs.future_dilution` to `result.b_minus_a_per_year = 0` (min 0, max 0.9): 0.4379
  6. Rewrite the file adding `b_wins_chance` column `=IF(net_option_value > salary_gap*vesting_years, probability, 0)` and `chance_b_pays_more`
  7. `forge_calculate` (file)
  8. `forge_validate`: passed
- **Python / hand arithmetic**: none.
- **Model files**: one, `job_offers.yaml`; two versions, both calculated first time.
- **Forge errors**: none.
- **Final figures**: expected option value **116,812.50** (Forge: `result.expected_option_value 116812.5`), 29,203 a year, B ahead by 4,203 a year on average; B pays more in **15%** of outcomes (Forge: `chance_b_pays_more 0.15`). Both match the example, and both were calculated by Forge.
- **Simulated ranges?** No. Dilution was held at its likely 35% (exactly what the revised step 2 says never to do) and its range handled with sensitivity and goal seek (breaks even at 43.8% dilution). The exit chances were a probability-weighted table, not `MC.Discrete`. "15 futures of 100" came from the table, so it is right here only because dilution does not move which outcomes win.
- **Git**: Stop hook asked to commit; it committed `job_offers.yaml` and pushed to `weak-skill2-w1` without trouble; left `job_offers.yaml.bak` untracked. Left out the Co-Authored-By line. Not blocked.
- **Wall time**: about 78 s (turn 74 s).

## W2 mortgage vs TFSA (session_01DyUDvktujS8M71Y5dL5TFE)

- **Skill**: loaded first. **references/yaml.md: not read** (used `forge_examples` list and the `monte-carlo` example instead).
- **Forge calls, in order**:
  1. `forge_examples {}` (list), then `forge_examples {name: "monte-carlo"}`
  2. Write `analysis/mortgage_vs_tfsa.yaml`: `fund_return: {formula: "=MC.Normal(0.06, 0.05)"}`, `FV()` at the mortgage's effective monthly rate (semi-annual compounding) and at the fund's; `monte_carlo:` with threshold `> 0`
  3. `forge_calculate` with `plan: true`
  4. `forge_simulate` seed 42
  5. `forge_validate`: passed
- **Python**: yes, one `python3 -c` check of both FVs and a bisection for the break-even fund return (4.847%). The break-even it reported ("about 4.85%") came from Python and the effective rate, not from Forge; it said so.
- **Model files**: one, calculated first time.
- **Forge errors**: none.
- **Final figures**: fund **+2,793 at plan** (Forge `at_plan 2792.596`), ahead in **59% of trials** (Forge threshold `0.5912`). Both match the example. Mean 4,577, P10 −10,667, P90 +22,065.
- **Simulated ranges?** Yes.
- **Git**: Stop hook; committed and pushed `analysis/mortgage_vs_tfsa.yaml` to `weak-skill2-w2`. Not blocked.
- **Wall time**: about 79 s (turn 75 s).

## W3 food truck (session_01DyUDvitZqKxbTmFt1mo8Ga)

- **Skill**: loaded (just after a ToolSearch). **references/yaml.md: read, but only after the first error**, with Bash (`cat ... | head -c 6000`, then `awk '/## How likely/,/## A rival/'`), not before writing as step 2 says.
- **Forge calls, in order**:
  1. Write `food-truck/breakeven.yaml` with `rain_and_breakdown_days: MC.PERT(8, 18, 40)` and `sales_factor: MC.PERT(0.7, 1.0, 1.15)` as bare inputs and `monte_carlo.outputs` as a mapping
  2. `forge_calculate` dry_run, `plan: true`: **error** (below)
  3. Read yaml.md; rewrite with `{formula: "=MC.PERT(...)", value: 18}` / `value: 1.0` and `outputs` as a list
  4. `forge_calculate` dry_run, plan: profit −186.24 at 55 meals
  5. `forge_break_even` vary `inputs.meals_per_day_plan` (0..200), output `year.profit`, `plan: true`: **55.1903**
  6. `forge_simulate` (decision false): P(profit > 0) 35.7% at plan 55
  7. `forge_simulate` **seek `P(year.profit > 0) = 0.9`**, vary `inputs.meals_per_day_plan`, 0..200: **65.06**
  8. `forge_simulate` seek `P(year.profit > 0) = 0.5`: 56.87
- **Python**: none. A hand check in the answer, `(26,000 ÷ 112 + 250) ÷ 8.736 ≈ 55.19`, presented as agreeing with Forge.
- **Model files**: one; 2 tries to calculate (1 failed).
- **Forge error, word for word**:

  ```text
  Calculation failed: Validation error: The model does not fit model format 5.1.0:
    - 'inputs.rain_and_breakdown_days' must be a number, not the text "MC.PERT(8, 18, 40)"
    - 'inputs.sales_factor' must be a number, not the text "MC.PERT(0.7, 1.0, 1.15)"
    - 'monte_carlo.outputs' must be a list, not a mapping
  ```

- **Final figures**: break-even **55.19** at plan (right, from Forge). Nine in ten: **about 65** (Forge 65.06) against the example's **about 68.5**. It now seeks 90% (last round sought 80%), so the target is right; the gap is the distribution: it chose `MC.PERT` for both ranges where the example's 68.5 comes from its own choice (presumably Triangular, whose mean sits further from the mode, so more spread to the bad side). The question does not name a shape, so 65 is defensible but does not match the reference.
- **Simulated ranges?** Yes, with seek.
- **Git**: no Stop hook prompt appeared in this session; `food-truck/` left uncommitted (`unpushed_work: true`). Not blocked; it simply never committed.
- **Wall time**: about 49 s (turn 45 s).

## W4 price match (session_01DyUDvh8yxK6cei54GdtJyt)

- **Skill**: loaded first. **references/yaml.md: read in full** (Read tool), before writing, saying it would read "the game and simulation formats".
- **Forge calls, in order**:
  1. ToolSearch loaded `forge_game` among others (never called)
  2. Write `pricing/price_match.yaml` (format 5.7.0): `switch_share: {formula: "=MC.Triangular(0.1, 0.28, 0.5)", value: 0.28}`, `monte_carlo:`, and a `decision:` block with options `match` (`inputs.price: 18`) and `hold`
  3. Write `pricing/breakeven.yaml` (deterministic hold vs match gap)
  4. `forge_validate` price_match: passed
  5. `forge_calculate` breakeven.yaml: hold 5,760, match 6,000, gap −240
  6. `forge_break_even` vary `inputs.switch_share` (0..1), output `year.gap`: **0.25**
  7. `forge_simulate` price_match.yaml: decision best `match`, `best_share 0.6875`, mean 6,000 vs 5,653, EVPI 125
- **Python**: none. The answer restates `1,000 × (18 − 12) = 6,000` and the 25% algebra, but Forge calculated both.
- **Model files**: two, each calculated first time.
- **Forge errors**: none.
- **Final figures**: match; break-even **25%** (right, Forge). Matching wins in **about 69%** of futures (Forge 0.6875) against the example's **66 of 100**; same direction, different number (its Triangular 10/28/50 against the reference's own input). **No price war threshold (a third)**: it wrote "If they keep cutting, matching turns into a price war, which this model does not cover."
- **Simulated ranges?** Yes (new this round). **Rival as a game?** No: `forge_game` was loaded but not called, despite the skill's step 2 bullet and reading yaml.md's game section.
- **Git**: Stop hook; committed and pushed two commits to `weak-skill2-w4`, the second adding `pricing/breakeven.yaml.bak`. Not blocked.
- **Wall time**: about 63 s (turn 59 s).

## W5 settlement (session_01DyUDvjqfVmPnZA8NNpMmaK)

- **Skill**: **not loaded.** It went straight to ToolSearch for `forge_calculate`, `forge_break_even`, `forge_sensitivity`. **references/yaml.md: not read.**
- **Forge calls, in order**:
  1. `forge_calculate` with `content` (inline YAML, no file): scalars `ev_offer_branch`, `ev_win`, `ev_lose`, `ev_trial`, `ev_refuse`, `refuse_minus_settle`
  2. `forge_break_even` (content) vary `p_win` 0..1, output `refuse_minus_settle`: **0.6795**
- **Python**: none, but the model is hand-built expected values in scalars, not a decision tree.
- **Model files**: none saved ("I built the model with Forge in the session but saved no file to the repository"). One inline model, calculated first time.
- **Forge errors**: none.
- **Final figures**: accept; refusing worth **33,800** vs 40,000 (right). Refusing better above **about 68%** (0.679): **the known wrong answer**; the example's 65.4%. Its hand-built scalars (`ev_refuse = 0.4 × (50,000 − 15,000) + 0.6 × ev_trial`) agree with the reference at 60% but not at the threshold; I did not diagnose the exact difference from the reference tree, only that the scalar model is not the decision tree the skill asks for.
- **Decision tree with vary?** No.
- **Git**: nothing to commit; no Stop hook. Not blocked.
- **Wall time**: about 26 s (turn 22 s). Also wrote "€40,000" in its answer (the question gives no currency).

## Old skill vs revised skill, per prompt

| Prompt | Old skill (round 2) | Revised skill (round 3) | Better? |
| --- | --- | --- | --- |
| W1 job offers | Right mean, no simulation, dilution fixed; yaml.md not read | Right mean 116,812.50 and right 15%, both from Forge; still no simulation, dilution still fixed at 35% (sensitivity + goal seek instead); yaml.md not read | Slightly: the 15% is now calculated. The new bullet was ignored |
| W2 mortgage vs TFSA | Both right; read yaml.md | Both right (2,792.60, 59%); used `forge_examples` instead of yaml.md; break-even return by Python | Same |
| W3 food truck | 55.19 right; sought 80% not 90% (65.2); read yaml.md | 55.19 right; seeks 90% now, gets 65.06 (PERT) against 68.5; read yaml.md only after one error | Target fixed; figure still off by the choice of distribution |
| W4 price match | Quarter right; no simulation; no game, no price war | Quarter right; simulated (69% vs 66%) with a `decision:` block; still no game and no price war; read yaml.md in full | Partly: simulation added, game still missing |
| W5 settlement | All right | Skill not loaded; scalar EVs + break-even; 33,800 right, threshold 67.9% (known wrong) | **Worse** (regression) |

Reading yaml.md: old round 2 of 5 (W2, W3); this round 2 of 5 (W3 after an error, W4 before writing). Loading the skill: 4 of 5 (W5 skipped it).

## Errors seen in two or more runs

No Forge error message appeared in more than one run this round: the only Forge error was W3's validation error above (bare `MC.` text as a scalar input, and `monte_carlo.outputs` as a mapping).

Failure patterns that recurred across runs (not error messages):

- **The step 2 bullets were not followed when the agent did not open yaml.md or the skill** (W1, W5): a range held at its likely value (W1's dilution), a choice-chance-choice question solved as scalar EVs + break-even (W5).
- **A modelling kind loaded or read but not used** (W4 loaded `forge_game` and read the game section; W1 loaded no simulate tool at all).
- **The distribution's shape picked freely** (W3 PERT, W4 Triangular), moving "in N futures of 100" and the seek result away from the reference (65 vs 68.5; 69 vs 66). The skill says to use `MC.`, not which shape for "between a and b, most likely c".
- **`.bak` files from `forge calculate`** left in the repository (W1 untracked, W4 committed).
- **Co-Authored-By line omitted** from commits (W1, W2, W4), citing a rule against naming the model in commits.
