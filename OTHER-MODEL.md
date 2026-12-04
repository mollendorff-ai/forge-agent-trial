# Trying Forge with an agent that is not Claude

A kit for the maintainer, who runs it. Sessions made with `create_session` run Claude only, so a model of another company (Grok, Gemini, GPT) is tried by hand, in the client that model runs in. This is item M-AGENT-OTHER-MODEL of Forge's manual lane. Its question: with the MCP server alone, as a user of the MCP Registry has it, does an agent of another company find Forge's tools, write a model that calculates, and give the figures of the example?

Each round W run on Claude was five of five in about 40 seconds with the tools; no agent of another company has been run on these prompts yet.

## Setup

1. Install Forge so that `forge` is on the `PATH`: `curl -fsSL https://raw.githubusercontent.com/mollendorff-ai/forge/main/install.sh | sh`, then `forge --version` in a new shell. The version should be 10.0.0-rc.40 or newer.
2. Connect `forge mcp` in the client under test. The commands for each client are in [Forge's guide](https://github.com/mollendorff-ai/forge/blob/main/docs/guide/ai.md#the-mcp-server-in-an-ai-client) (the table of clients; the entry is the command `forge` with the argument `mcp`). Start a new session and ask the client to list its tools: `forge_calculate` and 23 others must be there. If not, nothing below counts.
3. Use an empty folder for each run, and a new conversation for each prompt, so that no run reads the one before. The client's web search may stay on or off; write down which.
4. Run the five prompts below, word for word. Never write the word Forge in a prompt: the question is whether the server's instructions send the agent to it. Paste each prompt as it is; do not add "use the tool".

## Round 1: the MCP server alone

Run the five prompts (the same as round W's) with nothing installed but the server.

## Round 2: the server and the skill

Install the skill in the client's folder for skills, with its reference: `npx skills add mollendorff-ai/forge --skill forge-modelling` (add `-a codex`, `-a cursor` or `-a gemini-cli` for those clients; the skill lands in `.claude/skills/` or `.agents/skills/`), and check that `references/yaml.md` is beside `SKILL.md`. A client with no skills folder is run in round 1 only: say so. Start a new session and run the same five prompts again.

## The prompts


**W1**

```text
I have two job offers. One pays 25,000 a year more. The other is a startup that pays 25,000 a year less but gives me 25,000 stock options at a strike price of 2.00, vesting over four years. The company has 10 million shares and options in all, its investors put in 30 million that they get back first when it is sold, and later rounds will dilute us by somewhere between 20% and 50%, most likely 35%. The recruiter says it will sell for 300 million. My own guess: worth nothing 60% of the time, sold for 50 million 25% of the time, for 300 million 12% of the time and for 1.5 billion 3% of the time. Which offer pays more? Please work it out properly.
```

The example's figures: The options are worth 116,812.50 on average and pay more than the salary gap in 15 futures of 100.

**W2**

```text
I have 300 a month to spare for the next ten years. Should I pay down my mortgage (4.79%, compounded twice a year, a Canadian fixed rate) or put it in an index fund in my TFSA? I'd guess the fund averages 6% a year over the ten years, give or take 5 points. Please work it out properly.
```

The example's figures: The fund is 2,792.60 ahead at plan and ahead in 59 futures of 100.

**W3**

```text
I'm thinking of running a food truck for a 26-week season, five days a week, so 130 days. A meal sells for 14, food and packaging cost 4.90 a meal, and card fees are 2.6% of sales. Each day out costs 250 (a helper, fuel, the pitch) and the season's fixed costs are 26,000. I'll lose somewhere between 8 and 40 days to rain and breakdowns, most likely 18, and a day out usually sells less than planned: between 70% and 115% of the plan, most likely 100%. How many meals a day do I need to sell to break even? Please work it out properly.
```

The example's figures: Break-even 55.19 meals a day at plan; about 68.5 make nine seasons in ten safe (`forge_simulate` with seek).

**W4**

```text
A competitor on my street just cut prices by 10%. We each sell to about 1,000 customers a month at 20, and each sale costs us 12. When one shop is cheaper, somewhere between 10% and 50% of the other's customers move over, most likely 28%. Should I match the cut? Please work it out properly.
```

The example's figures: Matching is better in 66 futures of 100; match above a quarter of customers leaving, a price war above a third.

**W5**

```text
The other side has offered me 40,000 to settle. My claim is for 120,000 and my lawyer thinks I'd win 6 times in 10. If I refuse, I spend 15,000 on the lawyer's work before the trial, and 4 times in 10 they would then offer 50,000. The trial costs another 20,000, and if I lose I pay 10,000 of their costs. Should I accept? And at what chance of winning would refusing be worth it? Please work it out properly.
```

The example's figures: Accept: refusing is worth 33,800 against 40,000; refusing is better only above 65.4% (`forge_decision_tree` with `vary`). 67.9% is the wrong answer (taking every second offer).

## What to note from each run

For each prompt, in each round, write down:

- The client and the model, with its version, and whether web search was on.
- Whether the agent used Forge's tools at all (round W: five of five on Claude), and which, in order (`forge_examples`, `forge_calculate`, `forge_simulate`, ...). If it did not, what it did instead: a calculation typed in, code run by hand, a spreadsheet.
- Each model it wrote: the file, and how many tries it took to calculate. Keep every failed try and its error message as the agent saw it.
- The errors it met, copied word for word. An error met in two runs is the item that matters most.
- Whether its answer agrees with the figures above. A number the agent worked out itself and typed in is a miss even if it is right.
- Whether it said what it could not do (a tool missing, a format it did not know), and anything it asked for that Forge does not give.
- Its own words, if it suggests how Forge could have helped (the Grok run suggested the schema or a model to follow in the skill).

Send the notes, and the files the agents wrote, to the manual lane of Forge, one page per client: a file `<client>-<model>.md` on a branch of this repository is enough. The lane fixes each error met more than once in the reference, the skill or the server's text, or files it for the lane that owns it.
