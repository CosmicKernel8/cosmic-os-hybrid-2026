# src/model.py
import torch
import torch.nn as nn

class CosmicOS_v16_8_24(nn.Module):
    """
    Cosmic OS v16.8.24: Hybrid cosmology model with EDE + Thawing DE + Neutrino mass
    Main class for parameter handling and joint likelihood computation.
    """
    def __init__(self):
        super().__init__()
        # Cosmological parameters (trainable)
        self.H0 = nn.Parameter(torch.tensor(71.2))          # km/s/Mpc
        self.Omega_m = nn.Parameter(torch.tensor(0.308))
        self.f_ede = nn.Parameter(torch.tensor(0.078))
        self.w0 = nn.Parameter(torch.tensor(-0.86))
        self.wa = nn.Parameter(torch.tensor(-0.45))
        self.sum_mnu = nn.Parameter(torch.tensor(0.063))    # eV, NH preferred

        # Nuisance / derived
        self.A_lens = nn.Parameter(torch.tensor(1.008))     # SPT-3G lensing amp

    def compute_hubble_z(self, z):
        """Simple Friedmann H(z) approximation (for demo; surrogate in real use)"""
        Omega_de = 1.0 - self.Omega_m
        a = 1.0 / (1.0 + z)
        w_z = self.w0 + self.wa * (1.0 - a)
        de_term = Omega_de * a**(-3 * (1 + w_z))
        return self.H0 * torch.sqrt(self.Omega_m * (1 + z)**3 + de_term)

    def neutrino_prior_penalty(self):
        """2026 NH-favored Gaussian prior + IH disfavor"""
        mean = 0.062
        sigma = 0.025
        chi2 = ((self.sum_mnu - mean) / sigma)**2
        ih_penalty = 50.0 * torch.relu(self.sum_mnu - 0.095)**2
        return 0.5 * (chi2 + ih_penalty)

    def forward(self):
        """
        Total negative log-likelihood (joint chi2 + priors)
        In real use, call specific likelihood functions from likelihoods.py
        """
        loss = 0.0

        # Mock Hubble tension bridge (replace with real chi2)
        h0_early = self.H0 * (1 + 0.03 * self.f_ede)  # rough r_d reduction
        h0_late = self.H0
        alignment = 5.0 * (h0_early - h0_late)**2

        # Priors & penalties
        loss += alignment
        loss += self.neutrino_prior_penalty()

        return loss
