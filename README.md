# M2D-LIF-Jittor

Jittor reproduction of **M²D-LIF: Rethinking Multi-Modal Object Detection from the Perspective of Mono-Modality Feature Learning** (ICCV 2025).

## Project status

This repository is under active reproduction. It will contain an independent Jittor implementation only; the official PyTorch implementation is retained locally as a reference and is not copied here.

## Goal

M²D-LIF addresses *fusion degradation* in RGB-infrared object detection: a fused detector may weaken its own RGB or infrared representations. The implementation will reproduce:

- mono-modality distillation (M²D);
- local illumination-aware fusion (LIF);
- training and evaluation on the LLVIP dataset first;
- metric, loss, speed, and visualization comparisons with the official PyTorch baseline.

## Planned layout

```text
src/        Jittor model, loss, dataset, and utility modules
scripts/    Training, validation, environment checks, and data preparation
configs/    Dataset and experiment configuration files
logs/       Reproducible training logs and figures (not committed by default)
```

## Reference work

- Paper: Tianyi Zhao et al., *Rethinking Multi-Modal Object Detection from the Perspective of Mono-Modality Feature Learning*, ICCV 2025.
- Official PyTorch implementation: https://github.com/Zhao-Tian-yi/M2D-LIF
- Jittor: https://github.com/Jittor/jittor

## Citation

```bibtex
@InProceedings{Zhao_2025_ICCV,
  author    = {Zhao, Tianyi and Liu, Boyang and Gao, Yanglei and Sun, Yiming and Yuan, Maoxun and Wei, Xingxing},
  title     = {Rethinking Multi-Modal Object Detection from the Perspective of Mono-Modality Feature Learning},
  booktitle = {Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV)},
  year      = {2025},
  pages     = {6364--6373}
}
```
