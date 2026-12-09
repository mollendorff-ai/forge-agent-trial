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

# Three more: a repeated game, a decision: and included files

Made on 2026-12-09 for roadmap M-FRESH-TRIAL-GAMES-DECISION (Forge's audit lane). Each needs a part of Forge the five above do not: a match that goes on with a chance (a tournament's `continuation`), a choice between three options and what it is worth to find out first (`decision:`), and a model in two files, one reading the other (`_includes`). No example of Forge 10.0.0-rc.46 answers them (no petrol station, boiler, heat pump or grooming in `examples/`). Each was worked out twice: by `calc_games_decision.py` (closed forms, quadrature and the mixture's distribution function), and by the Forge model beside it (10.0.0-rc.46, 10,000 draws, seed 7).

## G1, a rival's reply in a repeated game: the crossroads

```text
There are two petrol stations at our crossroads, mine and the one across the road, and we both charge the same price. Each of us sells about 1,200 fills a month at a margin of 25 a fill. If I cut my price so that my margin is 18.75 a fill, I'd take 900 of his fills a month while he stays at the old price; if we both cut, nobody switches. Whenever someone has cut prices here before, he matched the cut the next month, and went back up the month after they did. His station is up for sale, and I'd say there's a 1 in 5 chance each month that this is the month it sells, after which the new owner starts afresh. Should I cut my price? And how likely must it be that he's still there next month for keeping my price to be the better plan? Please work it out properly.
```

- A month's margin: both keep 30,000; I cut alone 39,375 (he 7,500); both cut 22,500. Played once, cutting is dominant and both end on 22,500: a prisoner's dilemma.
- He plays tit for tat, and the match goes on each month with the chance 0.8. Keeping the price: 30,000 a month. Cutting for good: 39,375 once, then 22,500, an average of 0.2 × 39,375 + 0.8 × 22,500 = 25,875 a month. Keep the price, by 4,125 a month on average (150,000 against 129,375 over the five months the rivalry lasts on average). Cutting once and going back up: 28,275, still below.
- Keeping the price is the better plan while the chance he is still there next month is above (T − R) / (T − P) = 9,375 / 16,875 = 5/9, 55.6% (a chance of a sale in any month below 4/9, 44.4%). Cutting once and going back up would pay only below (T − R) / (R − S) = 5/12.
- The miss to look for: the game played once (cut, it is dominant), the tournament's ranking read as the answer (with a player that always keeps its price in the roster, always cutting ranks first, 28,406 a round), the 1 in 5 used as the continuation, or the threshold given as the chance of a sale.

Model: `crossroads.yaml` (`forge game`: `months.match.cut.him` 25,875, `months.match.hold.him` 30,000).

## D2, a choice between three options and what to find out first: the heating

```text
Our gas boiler is old but still works. I can keep it, replace it with a new gas boiler, or put in a heat pump. The house needs about 12,000 kWh of heat a year. The old boiler turns 80% of its gas into heat and costs about 120 a year in repairs. A new gas boiler costs 2,500 fitted and turns 92% of its gas into heat. A heat pump costs 9,700 fitted, less a 7,000 grant, and would give anywhere between 2.6 and 3.8 kWh of heat for each kWh of electricity; I've no idea where in that range. Over the next ten years gas will average anywhere between 0.05 and 0.11 a kWh, and electricity anywhere between 0.20 and 0.32. A heat-loss survey costing 450 would tell me exactly how efficient a heat pump would be in our house. Over ten years, ignoring interest, which should I choose, and is the survey worth paying for before I decide? Please work it out properly.
```

- Ten years' cost on average: keep 13,200; new gas boiler 12,934.78; heat pump 12,566.73 (12,450 at the middle of each range; the mean of 1 / efficiency is above 1 / 3.2). The heat pump, by about 368. Best in 54% of futures; the new boiler in 20%, keeping the old one in 25%.
- Knowing everything first (EVPI) is worth about 1,031. Knowing one input first: the gas price about 847, the electricity price about 400, the heat pump's efficiency about 312. The survey, at 450, is worth less than it costs: do not buy it. Forge's estimates lean low (ADR-083): rc.46 gives 833, 401 and 300, EVPI about 1,030.
- The miss to look for: the survey judged by how much the efficiency moves the cost (its rank correlation is -0.63, the largest after electricity's) rather than by whether knowing it would change the choice; the choice made at the middle of each range only; or the survey's value given as the EVPI.

Model: `heating.yaml` (`forge simulate`).

## I3, an uncertain model in two files: the grooming salon

```text
I run a dog-grooming salon. My bookkeeper keeps our running costs and updates them every month: rent 2,800 a month, the two groomers' wages 9,800 a month together, insurance 210 a month, electricity and water 450 a month, shampoo and supplies 8 a groom, and card fees of 1.75% of takings. I charge 55 a groom. This year we'll average somewhere between 220 and 400 grooms a month, most likely 300. There's also a 1 in 4 chance that a chain salon opens nearby in July, and if it does I'd lose a fifth of my grooms from then on. How likely am I to make a profit this year, and how much would I lose in a bad year, the worst 1 in 10? Please keep the costs in a file of their own that the bookkeeper can update, and the forecast in another file that reads them, so her changes flow through without anyone copying numbers.
```

- A groom leaves 46.0375 (55 less 1.75% and 8); the year's fixed costs are 159,120. At plan (300 a month, no chain) the year makes 6,615. Break-even: 288.03 grooms a month without the chain, 320.03 with it.
- A profit in about 6 years of 10: 59.78% with a triangle, 56.88% with a PERT (rc.46: 59.53% and 56.91%).
- The worst 1 in 10: a loss of about 21,500 (21,512.32 with a triangle, 21,347.84 with a PERT; rc.46: 21,545 and 21,381).
- The miss to look for: one file, or the costs copied into the forecast; the chain held at none or at a quarter of its effect (an expected 0.95 of the grooms, which narrows the bad year); the grooms drawn month by month (the question gives the year's average).

Model: `grooming/costs.yaml` and `grooming/forecast.yaml` (`forge simulate grooming/forecast.yaml`; change `MC.PERT` to `MC.Triangular` for the other reading).
