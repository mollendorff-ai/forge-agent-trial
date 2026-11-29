# Working on the financial models in this repository

A model is a YAML file that Forge (https://github.com/mollendorff-ai/forge) calculates. The AI writes YAML; Forge does the arithmetic. Never calculate a result yourself and type it in.

1. Start a new model from `forge_examples name=starter`. `_forge_version` is the model's format ("5.1.0"), not Forge's version.
2. In a group of scalars a formula is `{formula: "=price * 2"}`. In a table a column formula is a bare string, `"=price * 2"`. Do not swap them.
3. Change a model with `forge_edit` (`forge edit` in a terminal), not by writing the file again. It keeps comments and layout, changes the one thing asked, and refuses a name that is not in the model.
4. After a change, run `forge_validate` and read `passed`. A result that no longer matches its formula is a stale value, a formula with no result is not calculated yet (`uncalculated` names it), and either fails.
5. Results are written by `forge_calculate`, never typed. Commit a model only when `forge_validate` gives `passed: true`.
6. A model with `MC.` distributions is run with `forge_simulate`. `forge_calculate` refuses it; `plan: true` calculates it at its plan.
7. Check one result another way before reporting it: a hand calculation, or `forge_audit`, which shows the formula and the inputs behind it.
8. Read and write files only in the folder the server names. A relative path is relative to it.
9. Finish with the YAML of every model you changed, in full, with its file name.
