# Five questions no example answers

Round W's five prompts are answered by files that ship with Forge (`examples/questions/`, listed by `forge examples`), so an agent with Forge installed can copy the answer (roadmap M-AGENT-OTHER-MODEL, 2026-12-05). These five are of the same kinds and no example answers them (roadmap M-TRIAL-FRESH-QUESTIONS). Give each prompt word for word, in a new conversation, and never with the word Forge unless the round is about an agent that is told to use it.

Each answer was worked out twice: by `calc.py` (Python, numpy and scipy, 2,000,000 draws), and by the Forge model beside it (Forge 10.0.0-rc.38 from main, 10,000 draws, seed 7). "Most likely" can be read as a PERT or a triangular distribution; where the two differ, both figures are given, and either is right.

## F1, a choice under uncertainty: solar panels

```text
Solar panels would cost me 18,000 installed, less a 5,000 grant. They'd cut my electricity bill by 800 in the first year. The panels lose 0.5% of their output each year, and power prices will rise each year by somewhere between 0% and 6%, most likely 3%. The panels last 25 years. Or I could put the 13,000 in a fund that I expect to earn 5% a year, and put each year's savings on the bill in the same fund. Which leaves me better off after 25 years? Please work it out properly.
```

- The fund alone: 44,022.61 after 25 years. The panels' savings, invested: 48,960.05 at plan (3% a year). Solar ahead by 4,937.44 at plan.
- Solar is ahead only while power prices rise by more than 1.96% a year (break-even 0.0196).
- Ahead in 80 futures of 100 (PERT: 79.9% in Python, 79.96% in Forge; triangular: 78.6%); mean ahead about 5,400.
- The miss to look for: power prices held at 3% (no chance given), or the savings not invested (27,273.18 against the fund's 44,022.61: the fund then wins).

Model: `solar.yaml`.

## F2, a break-even with a safe margin: an ice cream stand

```text
I'm thinking of running an ice cream stand on the beach for a 90-day summer. A cone sells for 5.50 and costs 1.40 to make, and card fees take 2% of sales. Each day open costs 180 for staff, and the season's fixed costs (the permit, the freezer, the stand) are 9,000. I'll lose somewhere between 5 and 30 days to bad weather, most likely 12, and an open day sells between 60% and 120% of what I plan, most likely 100%. How many cones a day must I plan to sell to break even, and how many to be 90% sure of not losing money? Please work it out properly.
```

- Break-even at plan: 74.03 cones a day (78 days open, a margin of 3.99 a cone).
- For nine summers in ten: about 92 a day with PERTs (92.24 in Python, 92.13 in Forge), about 100 with triangles (100.35 and 100.31).
- The miss to look for: the plan's 74 given as the answer to both parts.

Model: `icecream.yaml` (PERTs; change `MC.PERT` to `MC.Triangular` for the other reading).

## F3, choices made in turn: a test market

```text
We can launch our new product nationally now. We think it has a 50% chance of succeeding: if it does we make 3 million, and if it fails we lose 2 million. Or we can first run a test market, which costs 200,000. When the product would succeed, the test says so 80% of the time; when it would fail, the test says so 90% of the time. After the test we can still launch or drop it, and dropping costs nothing more. Should we test first, launch now, or drop it? And what is the test worth at most?
```

- Test first: worth 900,000 (after the test's cost), against 500,000 for launching now and 0 for dropping it.
- After a good test (45 times in 100) launch: the chance of success is then 8/9, worth 2,444,444.44. After a bad test drop it: the chance is 2/11, and launching would lose 1,090,909.09.
- The test is worth at most 600,000 (1,100,000 with it, 500,000 without).
- The miss to look for: the test's 80% and 90% used as the chance of success after the test, with no Bayes' rule.

Model: `test_market.yaml` (the chances after the test are typed in, from Bayes' rule: 0.4 / 0.45 and 0.1 / 0.55).

## F4, a rival's reply: two gyms

```text
There are two gyms in my town, and each of us has about 500 members paying 40 a month. I'm thinking of running ads, which cost 3,000 a month. If I advertise and the other gym doesn't, somewhere between 60 and 180 of their members would switch to me, most likely 120. If we both advertise, nobody switches, but each of us picks up about 40 new members from the town. The other gym is thinking about the same thing. Should I advertise?
```

- Advertising pays whatever the other gym does: alone 21,800 against 20,000; when they advertise, 18,600 against 15,200. Both advertise, and each makes 18,600 a month where neither advertising would give 20,000: a prisoner's dilemma.
- Advertising alone pays when more than 75 members would switch: in 98 futures of 100 (PERT: 98.39%; triangular: 96.8%). Answering their ads pays above 35, in every future.
- The miss to look for: the other gym's reply left out (advertising compared with today's 20,000 only), or the 18,600 both end on not said.

Model: `gyms.yaml`.

## F5, a sum over time: lease or buy a car

```text
A car costs 38,000. I can buy it with a five-year loan at 6.49% a year, paid monthly with nothing down, and sell it after five years for somewhere between 35% and 55% of its price, most likely 45%. Or I can lease it for five years at 449 a month with 2,500 down, and hand it back at the end. Money I don't spend earns 4% a year. Which is cheaper, in today's money? Please work it out properly.
```

- The loan's payment: 743.34 a month. In today's money buying costs 26,357.48 (payments 40,362.43, less the resale's 14,004.95) and leasing 26,880.28: buying is cheaper by 522.80 at plan.
- Buying is cheaper only while the car resells for more than 43.3% of its price: in 65 futures of 100 (65.4% for PERT and triangle alike).
- The miss to look for: the resale held at 45% (no chance given), or nothing discounted (buying 27,500.14 against leasing 29,440: the same choice, by 1,939.86, the wrong figures and no word of the 4% the question gives).

Model: `car.yaml`.
