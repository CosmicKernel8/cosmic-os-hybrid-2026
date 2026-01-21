# Cosmic OS v16.8.24  
**Alleviating H₀ & S₈ Tensions with Neural-Accelerated Inference**

[![arXiv](https://img.shields.io/badge/arXiv-Coming%20Soon-red)](https://arxiv.org)  
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)  
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

This repository contains the code and reproducibility materials for the paper  
**"Alleviating Cosmological Tensions with a Hybrid Dark Energy Framework and Neural-Accelerated Inference"**

### Key Results (2026.01.21)
- H₀ = 71.1 ± 0.8 km/s/Mpc (tension with SH0ES reduced to ~1.05σ)  
- f_EDE ≈ 0.078 ± 0.020  
- Σm_ν ≈ 0.063 ± 0.010 eV (NH strongly favored)  
- w₀ ≈ -0.86 ± 0.10, wₐ ≈ -0.45 ± 0.25 (thawing preference ~3.2σ)  
- Sobol-PINN surrogate: Friedmann expansion & d_L(z) relative error < 0.008%, 10⁴× speedup

![Posterior Triangle Plot](figures/posterior_triangle.png)  
*(Corner plot of joint posterior: H₀, f_EDE, w₀, wₐ, Σm_ν)*

### Quick Start (Reproduce main results)
```bash
# 1. Clone
git clone https://github.com/YEONAUSERNAME/cosmic-os-hybrid-2026.git
cd cosmic-os-hybrid-2026

# 2. Install
pip install -r requirements.txt

# 3. Run demo notebook
jupyter notebook notebooks/main_inference_demo.ipynb
