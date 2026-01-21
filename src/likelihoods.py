# src/likelihoods.py
import torch

def chi2_planck_cmb(params):
    """Mock Planck CMB chi2 (acoustic scale + lensing)"""
    h0 = params['H0']
    f_ede = params['f_ede']
    predicted_theta = 0.01 * (1 - 0.03 * f_ede)  # rough r_d effect
    target_theta = 0.0104
    return ((predicted_theta - target_theta) / 0.0002)**2

def chi2_desi_bao_lya(params):
    """Mock DESI DR2 BAO + Ly-α chi2"""
    w0 = params['w0']
    wa = params['wa']
    # rough w_eff @ z~2
    w_eff = w0 + wa * (1 - 1/(1+2.33))
    return ((w_eff + 1.0) / 0.05)**2  # deviation from -1

def chi2_spt3g_lensing(params):
    """Mock SPT-3G lensing chi2"""
    A_lens = params.get('A_lens', 1.008)
    return ((A_lens - 1.01) / 0.04)**2

def chi2_pantheon_sn(params):
    """Mock Pantheon+ chi2 (very rough)"""
    return torch.tensor(0.0)  # placeholder; real은 full cov solve

def total_chi2(params):
    """Sum of all likelihood terms"""
    return (
        chi2_planck_cmb(params) +
        chi2_desi_bao_lya(params) +
        chi2_spt3g_lensing(params) +
        chi2_pantheon_sn(params)
    )
