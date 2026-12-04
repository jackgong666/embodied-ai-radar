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
**2026-12-04** · [full daily digest](daily/2026/2026-12-04.md)

- 🤏 [Post-Grasp Retrieval in Cluttered Scenes via Zero-Shot VLM-guided Spatial Reasoning and Active Perception](https://arxiv.org/abs/2612.04919)
- 🦾 [Zero-Tracker: Enabling Zero-Shot Cross-Embodiment Whole-Body Tracking via Dual-Space Jacobian Transformers](https://arxiv.org/abs/2612.05294)
- 🚚 [Complexity as Change Cost: A Unified Software Complexity Model and the Solvability Boundary of AI Coding Agents](https://arxiv.org/abs/2612.00752)
- 🧠 [DemoPrior: Learning a One-Shot Demo-to-Action Policy for Unseen Robot Tasks](https://arxiv.org/abs/2612.06043)
<!-- LATEST:END -->

## Featured

- 📌 [AnyGrasp in the wild: where it shows up in real robot systems](applications/anygrasp.md)
- 📌 [Weekly #1: Modular grasping vs. VLA, humanoid loco-manipulation, and composite robots in the factory](weekly/2026-W49.md)

## How it works

`scripts/fetch_arxiv.py` queries the arXiv API daily through GitHub Actions ([workflow](.github/workflows/daily-radar.yml)), filters by track and recency, de-duplicates against `data/seen.json`, and writes a dated digest. The weekly issues and application maps are hand-curated.

## License

Code: MIT. Written content: CC BY 4.0.
