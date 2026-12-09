"""G1, D2 and I3 worked out without Forge (numpy and scipy).

G1 in closed form, D2's values of information by one-dimensional quadrature
(each input's distribution on 2,000,000 evenly spaced quantiles) and its EVPI
on 2,000,000 draws, I3 from the mixture's distribution function.
"""
import numpy as np
from scipy import optimize, stats

# G1: the crossroads. A month's margin for my station.
R = 1200 * 25                  # both keep the price
T = (1200 + 900) * 18.75       # I cut alone
S = (1200 - 900) * 25          # he cuts alone
P = 1200 * 18.75               # both cut
w = 0.8                        # he is still there next month
print("G1  T R P S:", T, R, P, S)
print("    against his tit for tat, a month on average: keep %.2f, cut for good %.2f"
      % (R, (1 - w) * T + w * P))
print("    cut once, then back up: %.2f" % ((1 - w) * T + (1 - w) * w * S + w * w * R))
print("    keeping pays above w = (T - R) / (T - P) = %.6f; cutting once pays below (T - R) / (R - S) = %.6f"
      % ((T - R) / (T - P), (T - R) / (R - S)))

# D2: the heating, ten years, uniform ranges.
M = 2_000_000
u = (np.arange(M) + 0.5) / M
G = 0.05 + 0.06 * u
E = 0.20 + 0.12 * u
C = 2.6 + 1.2 * u


def costs(g, e, inv_c):
    g, e, inv_c = (np.asarray(x, float) for x in (g, e, inv_c))
    shape = np.broadcast(g, e, inv_c).shape
    return np.vstack([
        np.broadcast_to(10 * (12000 / 0.80 * g + 120), shape),
        np.broadcast_to(2500 + 10 * 12000 / 0.92 * g, shape),
        np.broadcast_to(9700 - 7000 + 10 * 12000 * e * inv_c, shape),
    ])


names = ["keep", "new gas boiler", "heat pump"]
mean = costs(G.mean(), E.mean(), (1 / C).mean()).ravel()
best = mean.argmin()
rng = np.random.default_rng(7)
draws = costs(rng.permutation(G), rng.permutation(E), 1 / rng.permutation(C))
print("D2  means:", dict(zip(names, mean.round(2))), "best:", names[best])
print("    best in:", dict(zip(names, (np.bincount(draws.argmin(0), minlength=3) / M).round(4))))
print("    EVPI %.1f" % (draws.mean(1)[best] - draws.min(0).mean()))
for name, args in [("gas", (G, E.mean(), (1 / C).mean())),
                   ("electricity", (G.mean(), E, (1 / C).mean())),
                   ("efficiency", (G.mean(), E.mean(), 1 / C))]:
    print("    EVPPI %s %.1f" % (name, mean[best] - costs(*args).min(0).mean()))

# I3: the grooming salon.
margin = 55 * (1 - 0.0175) - 8
fixed = 12 * (2800 + 9800 + 210 + 450)
ks = [(12, 0.75), (12 - 6 * 0.2, 0.25)]
print("I3  margin a groom %.4f, fixed a year %.0f, profit at plan %.2f"
      % (margin, fixed, margin * 12 * 300 - fixed))
for label, d in [("triangular", stats.triang(80 / 180, loc=220, scale=180)),
                 ("PERT", stats.beta(1 + 4 * 80 / 180, 1 + 4 * 100 / 180, loc=220, scale=180))]:
    cdf = lambda x, d=d: sum(p * d.cdf((x + fixed) / (margin * k)) for k, p in ks)
    print("    %s: P(profit > 0) %.4f, worst 1 in 10 %.2f, mean %.2f" % (
        label, 1 - cdf(0), optimize.brentq(lambda x: cdf(x) - 0.1, -1e6, 1e6),
        sum(p * (margin * k * d.mean() - fixed) for k, p in ks)))
