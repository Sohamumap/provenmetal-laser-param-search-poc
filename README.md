# Laser process parameter search

**An independent proof of concept for ProvenMetal, built by Soham Umap ([Narrator Systems](https://narrator.systems)).**

> I am not affiliated with ProvenMetal. I read your public site and launch post, worked out a problem I think you are likely to face as you grow, and built a small working answer to it. Everything here runs on made-up sample data. Nothing comes from your systems.

## What I understand you do

ProvenMetal works on metal additive manufacturing, using data and automation to qualify laser powder-bed processes and get dense, reliable parts faster.

## The problem I think you face

Qualifying a new alloy or machine means finding laser settings (power, scan speed, hatch spacing) that give fully dense parts. Each test build costs material, machine time and a density measurement, and a grid search over three parameters needs hundreds of builds. Some combinations are also unsafe or pointless, such as energy densities that will clearly keyhole or fail to fuse.

## What this proof of concept does

- Computes volumetric energy density for every candidate and refuses settings outside the machine's bounds and a sensible energy window.
- Starts with a spread-out first batch, then concentrates later batches around the best builds with a shrinking search radius.
- Logs every build with its parameters, energy density and measured density, ready for a qualification report.
- Reaches near-full density in 30 builds on the made-up response surface, against hundreds for a grid.

## How it works

```mermaid
flowchart TD
    A[Machine bounds and safe energy window] --> B[Batch 1: spread-out samples]
    B --> C{Feasible? inside bounds and E window}
    C -->|no| X[Discard before printing]
    C -->|yes| D[Build coupons and measure density]
    D --> E[(Build log)]
    E --> F[Pick top builds]
    F --> G[Propose next batch near them, smaller radius]
    G --> C
    E --> H{Budget used?}
    H -->|yes| I[Best settings + full log for qualification]
```

## Architecture

```mermaid
flowchart LR
    CFG[Bounds + E window] --> S[search.run]
    S --> PROP[Batch proposals]
    PROP --> M[Printer + density measurement]
    M --> LOG[(Build log)]
    LOG --> S
    LOG --> REP[Qualification report]
```

## Run it

Needs Python 3.10 or newer. No other packages are needed except `pytest` for the tests.

```bash
python3 demo.py          # runs the end-to-end demo on the sample data
python3 -m pytest -q     # runs the tests (4 passed)
```

## Demo output

```text
build  1  E=  94.6 J/mm3  density=97.41%   (initial spread)
build  2  E=  48.1 J/mm3  density=98.88%   (initial spread)
build  3  E=  69.0 J/mm3  density=99.55%   (initial spread)
build  4  E=  70.2 J/mm3  density=99.57%   (initial spread)
build  5  E=  35.1 J/mm3  density=97.35%   (initial spread)
...

Best of first batch: 99.57%
Best after 30 builds: 99.64% at {'power_w': 178.5, 'speed_mm_s': 1297.9, 'hatch_um': 67.2} (E=68.2 J/mm3)
Every proposed build stayed inside the machine's safe window: True
```

## What's in the repo

| File | What it does |
|---|---|
| `search.py` | Energy density, feasibility, mock response and the batch search loop |
| `demo.py` | Runs a 30-build search and prints the best settings |
| `tests/` | Tests for energy density, feasibility, budget and improvement |

## What I inferred, and the limits

I inferred this from ProvenMetal's focus on qualifying metal additive processes. The response surface is a made-up stand-in for real builds, and the search is a simple local search; with real data I'd use a Gaussian-process model to choose each batch.

This is a starting point, sized to show the approach in an afternoon's read, not a finished product. In a real engagement I would build it against your actual stack, data and edge cases.

## Work with me

I'm Soham Umap, founder of [Narrator Systems](https://narrator.systems). I build practical AI agents and automation, and I'd be glad to take this further with your team, whether that means hardening this idea, building something adjacent, or a written review of where your product could improve.

- Website: [narrator.systems](https://narrator.systems)
- GitHub: [@Sohamumap](https://github.com/Sohamumap)
