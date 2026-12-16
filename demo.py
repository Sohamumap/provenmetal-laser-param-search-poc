import random
from search import run, mock_density
rng = random.Random(42)
log = run(lambda p: mock_density(p, rng), budget=30, batch=5, seed=7)
for r in log[:5]:
    print(f"build {r['build']:2}  E={r['E']:6} J/mm3  density={r['density']}%   (initial spread)")
print("...")
best = max(log, key=lambda r: r["density"])
first = max(log[:5], key=lambda r: r["density"])
print(f"\nBest of first batch: {first['density']}%")
print(f"Best after {len(log)} builds: {best['density']}% at {best['params']} (E={best['E']} J/mm3)")
from search import feasible
print("Every proposed build stayed inside the machine's safe window:", all(feasible(r["params"]) for r in log))
