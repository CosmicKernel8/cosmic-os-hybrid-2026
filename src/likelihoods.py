# src/likelihoods.py
"""
Likelihood functions for Cosmic OS v16.8.24
Implements chi² terms for major cosmological probes (2026 data release level) 
"""

import torch
import numpy as np

# Mock data / constants (real use에서는 external data file or cobaya interface로 대체)
PLANCK_THETA_TARGET = 0.0104
PLANCK_THETA_SIGMA = 0.0002

DESI_BAO_DM_RD_TARGET = 38.99
DESI_BAO_DM_RD_SIGMA = 0.52

SPT3G_A_LENS_TARGET = 1.01
SPT3G_A_LENS_SIGMA = 0.04

NEUTRINO_NH_MEAN = 0.062
NEUTRINO_NH_SIGMA = 0.025
NEUTRINO_IH_THRESHOLD = 0.095

def chi2_planck_cmb(params):
    """
    Mock Planck CMB chi² (acoustic scale + lensing amplitude)
    Real: use full CAMB/CLASS likelihood or cobaya Planck module
    """
    H0 = params['H0']
    f_ede = params['f_ede']
    A_lens = params.get('A_lens', 1.008)

    # Rough r_d reduction effect on theta_*
    predicted_theta = PLANCK_THETA_TARGET * (1 - 0.03 * f_ede)
    chi2_theta = ((predicted_theta - PLANCK_THETA_TARGET) / PLANCK_THETA_SIGMA)**2

    # Lensing amplitude
    chi2_lens = ((A_lens - SPT3G_A_LENS_TARGET) / SPT3G_A_LENS_SIGMA)**2

    return chi2_theta + chi2_lens


def chi2_desi_bao_lya(params):
    """
    Mock DESI DR2 BAO + Ly-α forest chi²
    Real: use full DESI compressed likelihood or P(k) chain
    """
    w0 = params['w0']
    wa = params['wa']
    z_eff = 2.33  # Ly-α effective redshift

    a = 1.0 / (1.0 + z_eff)
    w_eff = w0 + wa * (1.0 - a)

    # Deviation from w = -1
    chi2_weff = ((w_eff + 1.0) / 0.05)**2  # rough scale

    # BAO DM/r_d mock
    chi2_bao = ((DESI_BAO_DM_RD_TARGET - 38.99) / DESI_BAO_DM_RD_SIGMA)**2

    return chi2_weff + chi2_bao


def chi2_pantheon_sn(params):
    """
    Mock Pantheon+ supernovae chi² (very simplified)
    Real: full covariance matrix + cholesky solve
    """
    H0 = params['H0']
    # Mock distance modulus deviation
    predicted_mu = 42.0 + 5.0 * np.log10(H0 / 70.0)  # rough
    return (predicted_mu - 42.0)**2 / 0.1**2  # placeholder


def chi2_spt3g_lensing(params):
    """
    SPT-3G TE/EE lensing reconstruction chi²
    Real: use SPT-3G lensing likelihood (2024/2025 release)
    """
    A_lens = params.get('A_lens', 1.008)
    return ((A_lens - SPT3G_A_LENS_TARGET) / SPT3G_A_LENS_SIGMA)**2


def neutrino_prior_penalty(params):
    """
    2026 NH-favored Gaussian prior + IH disfavor
    """
    sum_mnu = params['sum_mnu']
    chi2_nh = ((sum_mnu - NEUTRINO_NH_MEAN) / NEUTRINO_NH_SIGMA)**2
    ih_penalty = 50.0 * max(0.0, sum_mnu - NEUTRINO_IH_THRESHOLD)**2
    return 0.5 * (chi2_nh + ih_penalty)


def total_chi2(params):
    """
    Combined negative log-likelihood (all probes + priors)
    params: dict with keys 'H0', 'Omega_m', 'f_ede', 'w0', 'wa', 'sum_mnu', 'A_lens'
    """
    chi2 = 0.0

    chi2 += chi2_planck_cmb(params)
    chi2 += chi2_desi_bao_lya(params)
    chi2 += chi2_pantheon_sn(params)
    chi2 += chi2_spt3g_lensing(params)
    chi2 += neutrino_prior_penalty(params)

    return chi2


def log_likelihood(params):
    """Negative logL for MCMC/HMC sampler"""
    return -total_chi2(params)
