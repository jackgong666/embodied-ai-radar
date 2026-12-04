# AnyGrasp in the Wild

*How a dense 6-DoF grasp detector became the "grasping module" of modern open-vocabulary robot systems.*

**AnyGrasp** ([Fang et al., arXiv:2212.08333](https://arxiv.org/abs/2212.08333), T-RO 2023) predicts dense, full-DoF parallel-jaw grasps from a single-view point cloud. It stays robust to depth noise and tracks grasps temporally for dynamic objects. It descends from the GraspNet-1Billion benchmark line.

## The recurring pattern

Across recent systems, AnyGrasp almost always sits in the same slot:

```
language query ──► open-vocab detector / segmenter (LangSAM, Grounding-DINO, OWL-ViT…)
                                 │ mask
RGB-D ──► AnyGrasp ──► dense grasp candidates ──► mask filter ──► reachability / collision check ──► execute
```

**Why this matters:** AnyGrasp answers *how* to grasp, and a VLM answers *what* to grasp. Keeping the two separate is still competitive with end-to-end VLAs for open-vocabulary picking in the real world.

## Systems built on AnyGrasp

| System | Platform | How AnyGrasp is used | Takeaway |
|---|---|---|---|
| [OK-Robot](https://arxiv.org/abs/2401.12202) (2024) | Hello Robot Stretch, homes | Navigate to target, AnyGrasp proposes collision-free grasps, LangSAM mask filters to the queried object | Off-the-shelf modules plus careful integration beat bespoke models; most failures came from integration, not grasping |
| [DREAM](https://arxiv.org/abs/2606.00576) (2026) | Mobile manipulator | AnyGrasp proposals are filtered by the segmentation mask, with a heuristic top-down fallback and two-stage execution | The authors flag AnyGrasp failures on **specular or noisy depth** and add a fallback, a lesson that carries straight into factory parts |
| [Legged language-guided grasping](https://arxiv.org/abs/2603.07866) (2026) | Quadruped + arm | Open-vocab target selection, then grasp generation, then **base repositioning for reachability** | Grasp quality is not enough on a mobile base; the base pose has to join the optimization |

## Where it is being challenged

- **[GraspVLA](https://arxiv.org/abs/2505.03233)** reports beating AnyGrasp on some transfer tasks with a grasping-specific VLA pre-trained on synthetic data. To watch: whether this holds on cluttered industrial bins.
- **Part-aware grasping** ([AnyPart, arXiv:2406.05951](https://arxiv.org/abs/2406.05951)) targets *which part* to grasp, such as a handle, which a geometry-only detector does not model.

## Practitioner notes (from deploying AnyGrasp)

- **Depth is the bottleneck:** reflective metal, transparent packaging and black plastic break the point cloud before they break the network. Budget for sensor choice and depth completion.
- **Mask filtering does most of the work:** grasp candidates are cheap, but the segmentation quality decides whether you grasp the right object.
- **On a mobile base** (AGV or composite robot), re-check reachability after localization error. A good grasp at the wrong base pose is a failed pick.
- **Humanoids:** AnyGrasp is parallel-jaw. Mapping it to dexterous hands needs a retargeting step or a separate dexterous grasp model.

*Living document. PRs and suggestions welcome.*
