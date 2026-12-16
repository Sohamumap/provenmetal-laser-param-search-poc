from search import energy_density, feasible, run, mock_density, BOUNDS

def test_energy_density():
    assert round(energy_density({"power_w": 200, "speed_mm_s": 1000, "hatch_um": 100}), 1) == 66.7

def test_infeasible_outside_bounds():
    assert not feasible({"power_w": 500, "speed_mm_s": 1000, "hatch_um": 100})

def test_all_builds_feasible_and_budget():
    log = run(mock_density, budget=20, batch=4)
    assert len(log) == 20 and all(feasible(r["params"]) for r in log)

def test_search_improves():
    log = run(mock_density, budget=30, batch=5, seed=1)
    assert max(r["density"] for r in log) >= max(r["density"] for r in log[:5])
    assert max(r["density"] for r in log) > 99.4
