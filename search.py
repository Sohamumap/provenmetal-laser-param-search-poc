"""Search laser process parameters (power, scan speed, hatch spacing) for a target material.

Each real build is expensive, so the search proposes a small batch at a time, learns from
results, and never proposes settings outside the machine's safe window. Here a made-up
response surface stands in for the real build-and-measure step."""
import math, random

BOUNDS = {"power_w": (150, 400), "speed_mm_s": (500, 2000), "hatch_um": (60, 140)}
LAYER_UM = 30


def energy_density(p):
    """Volumetric energy density E = P / (v * h * t) in J/mm^3."""
    return p["power_w"] / (p["speed_mm_s"] * p["hatch_um"] / 1000 * LAYER_UM / 1000)


def mock_density(p, rng=None):
    """Made-up response: relative density peaks near E = 65 J/mm^3; too low leaves lack-of-fusion
    pores, too high causes keyholing. Slight noise like a real measurement."""
    e = energy_density(p)
    d = 99.6 - 0.0025 * (e - 65) ** 2 - (0.8 if e > 95 else 0)
    if rng:
        d += rng.gauss(0, 0.05)
    return max(80.0, min(99.9, d))


def feasible(p, e_window=(35, 110)):
    in_bounds = all(lo <= p[k] <= hi for k, (lo, hi) in BOUNDS.items())
    return in_bounds and e_window[0] <= energy_density(p) <= e_window[1]


def sample(rng):
    return {k: round(rng.uniform(lo, hi), 1) for k, (lo, hi) in BOUNDS.items()}


def perturb(p, rng, scale):
    q = {}
    for k, (lo, hi) in BOUNDS.items():
        q[k] = round(min(hi, max(lo, p[k] + rng.gauss(0, scale * (hi - lo)))), 1)
    return q


def run(evaluate, budget=30, batch=5, seed=0):
    rng = random.Random(seed)
    log = []
    while len(log) < budget:
        if len(log) < batch:
            cands = [sample(rng) for _ in range(batch * 4)]
        else:
            best = sorted(log, key=lambda r: -r["density"])[:3]
            scale = max(0.03, 0.2 * (1 - len(log) / budget))
            cands = [perturb(b["params"], rng, scale) for b in best for _ in range(batch * 2)]
        cands = [c for c in cands if feasible(c)][:batch]
        for c in cands:
            log.append({"build": len(log) + 1, "params": c, "E": round(energy_density(c), 1), "density": round(evaluate(c), 2)})
    return log
