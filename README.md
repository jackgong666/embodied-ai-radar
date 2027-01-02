# 🛰️ Embodied AI Radar

> A practitioner's radar for **frontier robot learning that is actually getting deployed**: grasping, humanoids, and mobile manipulation in factories and warehouses.

Maintained by an engineer who ships these systems: AnyGrasp-based picking, humanoid robots, and JAKA Kargo mobile manipulators. Papers are read with one question in mind: **does this survive a real cell, a real AGV, a real customer?**

[![Daily arXiv radar](../../actions/workflows/daily-radar.yml/badge.svg)](../../actions/workflows/daily-radar.yml)

## What's inside

| Section | What it is | Cadence |
|---|---|---|
| [`weekly/`](weekly/) | **Curated deep-dives** with engineering commentary: what's new, what's deployable, and what I'd try on hardware | Weekly |
| [`applications/`](applications/) | **Application maps** that trace how core methods (e.g. AnyGrasp) show up in real robot systems | Living docs |
| [`daily/`](daily/) | Auto-collected arXiv feed across 4 tracks, de-duplicated | Daily |

## Tracks

- 🤏 **Grasping & Dexterous Manipulation**: 6-DoF grasp detection (AnyGrasp / GraspNet lineage), bin picking, dexterous hands
- 🦾 **Humanoid Robots**: whole-body control, loco-manipulation, sim-to-real
- 🚚 **Mobile Manipulation & AMR/AGV**: composite robots, warehouse and intralogistics, open-vocabulary pick-and-place
- 🧠 **Robot Foundation Models**: VLA, diffusion policies, generalist policies

## Latest

<!-- LATEST:START -->
**2027-01-02** · [full daily digest](daily/2027/2027-01-02.md)

- 🤏 [DexTactile-Harness: Visuotactile In-Context Learning for Dexterous Manipulation](https://arxiv.org/abs/2612.50100)
- 🦾 [DOTS: Demonstration-Guided Humanoid Obstacle Course Traversal from Single-Obstacle Motions](https://arxiv.org/abs/2612.49972)
- 🧠 [From Actions to Consequences: Consequence-Grounded Action Latents with Test-Time Alignment for Robot Policies](https://arxiv.org/abs/2612.49918)
<!-- LATEST:END -->

## Featured

- 📌 [AnyGrasp in the wild: where it shows up in real robot systems](applications/anygrasp.md)
- 📌 [Weekly #5: The learned grasp detector gets competition, and base pose, odometry and normalization decide the rest](weekly/2026-W53.md)
- 📌 [Weekly #4: Keep the trained model, fix the layer around it: grasp re-ranking, joint gains, and crooked parts](weekly/2026-W52.md)
- 📌 [Weekly #3: The failures around the grasp: blind retreats, bad base poses, and a moved camera](weekly/2026-W51.md)

## How it works

`scripts/fetch_arxiv.py` queries the arXiv API daily through GitHub Actions ([workflow](.github/workflows/daily-radar.yml)), filters by track and recency, de-duplicates against `data/seen.json`, and writes a dated digest. The weekly issues and application maps are hand-curated.

## License

Code: MIT. Written content: CC BY 4.0.
