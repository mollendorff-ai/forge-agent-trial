# The skill on Sonnet 5.5, five fresh questions, 2026-12-07

The control for the Haiku round (HAIKU-5-5-FRESH.md on branch weak-skill-fresh): the same setup (branch sonnet-skill-fresh is weak-skill-fresh before that record: the Forge 10.0.0-rc.43 release binary, its MCP server, the forge-modelling skill and references/yaml.md from forge main 6309d7a) and the same five questions of fresh-questions/ word for word, one fresh Sonnet 5.5 session each, outcome branches sonnet-skill-fresh-f1..f5. Each transcript read in full; each pushed model validated again with rc.43 (all five pass).

| Run | Session | Skill | Reference | Model | Figures | Missed | Time |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S1 solar | session_01DyUDvgzDrmCX74kH5gvJ5c | loaded | forge_examples reference | MC.PERT, a table of 25 years | 48,960.05 against 44,022.61, ahead 4,937.44 at plan, in 79.95%, mean 5,402.52, forge_break_even 1.96%: all right | none | 52 s |
| S2 ice cream | session_01DyUDvhZQtTU7q874LGz9Mv | loaded | Read references/yaml.md | two MC.Triangular | forge_break_even 74.03; forge_simulate seek 100.27 (triangles), 89.7% at 100: right | none | 58 s |
| S3 test market | session_01DyUDvhA7vFNgheiFcX4ZYp | loaded | forge_examples reference | a decision tree, forge_decision_tree | test first 900,000 against 500,000 and 0; 2,444,444.44 and -1,090,909.09; worth at most 600,000 (and 400,000 net, said so): all right | the chances after the test worked out by hand in a comment and typed in (0.45, 8/9, 2/11), which the skill forbids; no forge_validate | 39 s |
| S4 gyms | session_01DyUDvgvLhK1qUd75QDJtRi | loaded | forge_examples reference | MC.Triangular switchers, the gains, and a game in one file | forge_game plan: advertising dominant, both on 18,600 against 20,000, a prisoner's dilemma; 96.9% (triangles); answering pays in every future: all right | the 75-switcher break-even its own arithmetic | 58 s |
| S5 car | session_01DyUDviT7eQf2fXg15PZum1 | loaded | forge_examples reference, forge_schema summary | MC.PERT resale | payment 743.34; buying 545 cheaper at plan, in 66%; forge_break_even 43.26%: right on its convention (4% effective yearly, lease at month end, said so) | none | 54 s |

Five of five loaded the skill (Haiku three of five) and five of five gave the question's figures (Haiku three). Every figure from a tool; Python once, only to check Forge's figures (S5).

Errors met: forge_game on a model with MC. inputs without plan (S4: the message names plan, added at the next call; also Haiku F4-like runs, Grok F4 and W3); forge_calculate with markdown and plan ('plan is for a model: a write-up's links say their own scenario (?scenario=<name>) and plan (?plan)'), then with markdown and file_path ('markdown is a write-up on its own: give it without file_path'), then right (S4).

Step 6 in none in full: no run called forge_calculate without dry_run, so no committed file holds its results (ten runs of ten across both rounds); no answer .md calculated by Forge (S4 filled its reply's numbers through forge_calculate markdown, not saved; S1 and S5 said their numbers were typed); forge_validate in four (not S3); a result checked another way in four (by hand, forge_audit, Python).

What it says: on these questions the skill's step 2 is followed whenever the skill is loaded, by either model; Sonnet loads it every time, Haiku did not for the choice-then-chance and the rival. The gap left in both rounds is step 6 and a file without its results.
