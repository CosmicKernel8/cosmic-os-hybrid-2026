# 🌌 Cosmic OS v16.8.24
> **Alleviating $H_0$ & $S_8$ Tensions with Neural-Accelerated Inference**

<p align="left">
  <img src="https://img.shields.io/badge/arXiv-Coming%20Soon-red" alt="arXiv">
  <img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License">
  <img src="https://img.shields.io/badge/Python-3.10+-blue.svg" alt="Python">
  <img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=flat&logo=pytorch&logoColor=white" alt="PyTorch">
</p>

---

## 📌 Abstract
Reproducibility package for the research:  
**"Alleviating Cosmological Tensions with a Hybrid Dark Energy Framework and Neural-Accelerated Inference"**

This repository introduces a hybrid cosmological framework coupling **Early Dark Energy (EDE)**, **Thawing Quintessence**, and **Minimal Neutrino Mass** to resolve current cosmological tensions, accelerated by a custom **Sobol-PINN surrogate**.

## 🚀 Key Results (2026.01.21)
* **$H_0$ Resolution**: $71.1 \pm 0.8$ km/s/Mpc (Tension reduced to $\sim 1.05\sigma$).
* **Dark Energy Dynamics**: $w_0 \approx -0.86$, $w_a \approx -0.45$ (Thawing preference $\sim 3.2\sigma$).
* **Neutrino Sector**: $\sum m_\nu \approx 0.063 \pm 0.010$ eV (Normal Hierarchy strongly favored).
* **AI Performance**: Sobol-PINN surrogate achieves $\mathbf{10^4 \times}$ speedup with mean relative error $\mathbf{< 0.004\%}$.

---

## 📊 Visualizations
| Joint Posterior | Thawing Evolution | Surrogate Validation |
| :---: | :---: | :---: |
| ![Posterior](figures/posterior_triangle.png) | ![w(z)](figures/wz_evolution.png) | ![Validation](figures/surrogate_validation.png) |

---

## 🛠️ Quick Start
To reproduce the main results, run the demo notebook:

```bash
# 1. Clone & Enter Repo
git clone [https://github.com/CosmicKernel8/cosmic-os-hybrid-2026.git](https://github.com/CosmicKernel8/cosmic-os-hybrid-2026.git)
cd cosmic-os-hybrid-2026

# 2. Setup Environment (Recommended)
python -m venv venv
# Windows: venv\Scripts\activate | Linux: source venv/bin/activate

# 3. Install Dependencies
pip install -r requirements.txt

# 4. Launch Inference Demo
jupyter notebook notebooks/main_inference_demo.ipynb

```

> **Tip**: In Jupyter, use `Kernel -> Restart & Run All` to generate the ablation tables and plots.

---

## 📂 Repository Structure

```text
.
├── notebooks/          # Reproducibility & demo notebooks
├── src/                # Core Source Code
│   ├── model.py        # Cosmic OS model class
│   ├── surrogate.py    # Sobol-PINN implementation
│   └── likelihoods.py  # DESI DR2, SPT-3G, Planck functions
├── figures/            # Main paper plots (PNG)
├── data/               # Mock chains & configurations
├── requirements.txt    # Dependency list
└── LICENSE             # MIT License

```

## 🔗 Data Sources

* **DESI DR2**: [Official Portal](https://data.desi.lbl.gov/public/dr2/)
* **Planck PR4**: Planck Legacy Archive
* **ACT DR6**: [Atacama Cosmology Telescope](https://act.princeton.edu/public/data)
* **Pantheon+**: Scolnic et al. (2022)

---

## ✉️ Contact & Citation

If you use this framework, please cite our upcoming arXiv paper.

**Questions?** Open an [Issue](https://www.google.com/search?q=https://github.com/CosmicKernel8/cosmic-os-hybrid-2026/issues) or DM **@CosmicKernel8**.

*Happy Cosmology Hacking ♡*

```

---

















