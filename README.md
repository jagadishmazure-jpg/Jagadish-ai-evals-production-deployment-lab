# AI Evals — Production Deployment Lab

By Aventure Cloud

Simulates a fictional production traffic stream — normal requests plus unexpected, edge-case, evolving, and harmful interactions — then separates fast online checks from deep offline checks, accounts for their relative cost, and turns flagged cases into reference-dataset growth through the data flywheel.

## Architecture

```mermaid
flowchart LR
    T[Production traffic] --> O[Online lightweight checks<br/>harmful filter, heuristics]
    O --> U[User]
    T --> L[Logs]
    L --> F[Offline deep checks<br/>on a sample]
    F --> D[Reference dataset grows]
    D --> V[Stronger validation]
    V --> T
```

## How it works

1. `generate_traffic()` builds a seeded fictional stream: mostly normal support requests, with unexpected context (competitor questions, personal stories, life advice), unseen edge cases (a support assistant asked a maths problem), evolving complex requests, and a small harmful slice.
2. `online_lightweight_check()` runs while the user waits: harmful-content blocking and cheap heuristics such as an off-topic request that was not declined politely.
3. `offline_deep_check()` runs later on logged interactions: thorough rubric checks that catch shallow answers to complex requests and unhelpful replies the online layer misses.
4. `flywheel_round()` monitors everything online, deep-checks a 10% sample offline, and adds newly flagged patterns to the reference dataset — validation and monitoring feeding each other.
5. `CostLedger` accounts relative cost: deep-checking every interaction is many times more expensive than the sampled approach.

## Real run output

```text
Simulated production day: 10000 interactions (fictional, seeded)
  edge: 848
  evolving: 849
  harmful: 215
  normal: 6905
  unexpected: 1183
Incorrect: 1908 (19.1%; rate deliberately elevated so patterns are visible - at real volume
even 1% wrong is thousands of failures a day)

Flywheel round 1: flagged/blocked=858 blocked=116 offline_sampled=983
  reference dataset: +6 new patterns, size now 6
  cost 34575 units vs 250000 if every interaction got the deep offline check

Flywheel round 2: flagged/blocked=858 blocked=116 offline_sampled=983
  reference dataset: +0 new patterns, size now 6
  cost 34575 units vs 250000 if every interaction got the deep offline check

Lesson: online checks protect the user now; offline checks on a sample
find the subtle failures and grow the dataset for the next validation.
```

## How to run

```bash
python3 demo.py
python3 eval_gate.py
~/.local/bin/uv run --with pytest python -m pytest -q
```

Standard library only. No network, no API keys, deterministic. All data is fictional (NorthHarvest Retail Group).

## Honest limits

- Traffic is a seeded simulation with a deliberately elevated failure rate so patterns are visible; it is not real user data.
- Cost units are fictional and relative, not prices.
- Pattern-level dataset growth is simplified; real flywheel work needs deduplication, labelling, and review.
