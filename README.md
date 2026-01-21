# 🌌 Cosmic OS v16.8.24  
**Alleviating H₀ & S₈ Tensions with Neural-Accelerated Inference**

[![arXiv](https://img.shields.io/badge/arXiv-Coming%20Soon-red)](https://arxiv.org)  
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)  
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

Reproducibility package for the paper:  
**Alleviating Cosmological Tensions with a Hybrid Dark Energy Framework and Neural-Accelerated Inference**

### 🗝️ Key Results (2026.01.21)
- H₀ = 71.1 ± 0.8 km/s/Mpc (tension with SH0ES reduced to ~1.05σ)  
- f_EDE ≈ 0.078 ± 0.020  
- Σm_ν ≈ 0.063 ± 0.010 eV (normal hierarchy strongly favored)  
- w₀ ≈ -0.86 ± 0.10, wₐ ≈ -0.45 ± 0.25 (thawing preference ~3.2σ)  
- Sobol-PINN surrogate: mean relative error ~0.004% in H(z), ~10⁴× speedup

![Joint Posterior (Mock Samples)](figures/posterior_triangle.png)  
![Thawing Dark Energy Evolution](figures/wz_evolution.png)  
![Surrogate Validation: H(z) vs Friedmann](figures/surrogate_validation.png)

### 🏃 Quick Start
```bash
# 1. Clone & enter
git clone https://github.com/CosmicKernel8/cosmic-os-hybrid-2026.git
cd cosmic-os-hybrid-2026

# 2. Virtual environment (recommended)
python -m venv venv
venv\Scripts\activate   # Windows
# source venv/bin/activate   # macOS/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run demo notebook
jupyter notebook notebooks/main_inference_demo.ipynb
```

### 📕Repository Structure
```
.
├── notebooks/                  # Reproducibility & demo notebooks
│   └── main_inference_demo.ipynb
├── src/                        # Core source code
│   ├── model.py                # Cosmic OS model class
│   ├── surrogate.py            # Sobol-PINN surrogate
│   └── likelihoods.py          # DESI, SPT-3G, Planck, Pantheon+, neutrino chi²
├── figures/                    # Main paper plots
│   ├── posterior_triangle.png
│   ├── wz_evolution.png
│   └── surrogate_validation.png
├── data/                       # Mock chains & configs (placeholder)
├── weights/                    # Pre-trained surrogate (optional)
├── requirements.txt
├── .gitignore
└── LICENSE
```

### 📈 Data Sources
- DESI DR2 BAO & Ly-α: https://data.desi.lbl.gov/public/dr2/  
- Planck PR4: Planck Legacy Archive  
- ACT DR6 lensing: https://act.princeton.edu/public/data  
- SPT-3G: SPT-3G public data releases  
- Pantheon+: Scolnic et al. (2022)

### Citation
If you use this code or results, please cite the paper (arXiv link coming soon).

Questions? Open an issue or DM me @CosmicKernel8.
```














