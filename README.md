# Open Source State-Of-the-Art Solution for Romanian Speech Recognition — SpeD 2025 🗣️

This repository contains the codebase and resources developed for the paper:

> *Open Source State-Of-the-Art Solution for Romanian Speech Recognition*  
> Presented at **SpeD 2025 – International Conference on Speech Technology and Human–Computer Dialogue**  
> [https://arxiv.org/abs/dummy-link](https://arxiv.org/abs/dummy-link)

This project is built on top of the [NVIDIA NeMo](https://github.com/NVIDIA/NeMo) framework (version 2.3.1) and focuses on **developing a Romanian Offline ASR model** based on the **FastConformer Hybrid TDT-CTC architecture**. We further enhance decoding with an **[external KenLM N-gram language model](https://github.com/kpu/kenlm)** for improved accuracy.


Our system achieves **state-of-the-art (SOTA)** performance across **7 different Romanian evaluation datasets**.

---

## 🧠 Overview

- 🏆 **Model:** FastConformer Hybrid TDT-CTC  
- 🇷🇴 **Language:** Romanian  
- 📊 **Benchmark:** 7 public evaluation datasets  
- 🪄 **Features:**  
  - Offline ASR for Romanian  
  - Trained N-gram Language model on Romanian text
  - Fully reproducible evaluation setup

This repository provides:
- The **model training and inference pipeline** (adapted from NeMo)
- **Evaluation scripts** and **annotations** used for benchmarking
- Ready-to-use pretrained models hosted on Hugging Face

- The `manifests/` folder provides the **annotation manifests used to evaluate our ASR model** on 7 datasets. This allows other researchers to benchmark their own systems under **identical conditions**, ensuring fair comparison in future studies.

---

## 🤗 Hugging Face Models

- **ASR Model:** [https://huggingface.co/username/asr-model](https://huggingface.co/username/asr-model)  
- **N-gram Language Model:** [https://huggingface.co/username/ngram-model](https://huggingface.co/username/ngram-model)

These models can be directly integrated with the pipeline in this repository.

---

## ⚡ Installation Instructions

This project builds on top of [NVIDIA NeMo](https://github.com/NVIDIA/NeMo).  
We recommend installing it via **Conda + Pip** for most use cases.

### 1. Conda / Pip (Recommended)

```bash
# Create and activate a fresh environment
conda create --name nemo python==3.10.12
conda activate nemo

# Install NeMo Toolkit
pip install "nemo_toolkit[all]"
```

If you want a specific NeMo version:

```bash
git clone https://github.com/NVIDIA/NeMo
cd NeMo
git checkout @${REF:-'main'}
pip install '.[all]'
```
---
### 2. Install Specific Domains

This project primarily uses the ASR domain, but you may install other domains if needed.

```bash
pip install "nemo_toolkit[asr]"        # ASR domain (required)
pip install "nemo_toolkit[nlp]"        # Optional
pip install "nemo_toolkit[tts]"        # Optional
pip install "nemo_toolkit[vision]"     # Optional
pip install "nemo_toolkit[multimodal]" # Optional
```
---
## Evaluation & Benchmarking

This model was evaluated on 7 Romanian datasets, covering various domains and accents.
The `manifests/` folder includes the exact annotation files used for these benchmarks, ensuring reproducible research.

To evaluate your own model using our benchmark:

---
## Citation

If you use this repository, the pretrained models, or the provided manifests in your work, please cite:

```
@inproceedings{yourname2025sped,
  title={Title of the Paper Goes Here},
  author={Your Name and Collaborators},
  booktitle={International Conference on Speech Technology and Human–Computer Dialogue (SpeD)},
  year={2025},
  url={https://arxiv.org/abs/dummy-link}
}
```

Also consider citing the original NVIDIA NeMo framework:
```
@article{kuchaiev2019nemo,
  title={NeMo: a toolkit for building AI applications using Neural Modules},
  author={Kuchaiev, Oleksii and Ginsburg, Boris and others},
  journal={arXiv preprint arXiv:1909.09577},
  year={2019}
}
```

---
## License

- Portions of this code are derived from NVIDIA NeMo
 under the Apache License 2.0.

- Additional modifications and contributions © 2025 [Gabriel Pirlogeanu].

- Evaluation manifests are released for research use.

---
## Contact

For questions or collaborations: gabriel.pirlogeanu@gmail.com