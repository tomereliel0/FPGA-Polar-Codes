# channel.py
import numpy as np

def bpsk(x):
    """
    BPSK - Binary Phase Shift Keying modulation. Maps bits to symbols:
    0 -> +1, 1 -> -1.
    """
    return 1.0 - 2.0 * x  # 2.0 * x making 0 -> 0 and 1 -> 2, then subtracting from 1 gives 0 -> 1 and 1 -> -1.  

def ebn0_to_sigma(ebn0_db, R):
    """
    Convert Eb/N0 (in dB) to noise standard deviation for unit-energy BPSK.
    Noise std for unit-energy BPSK: sigma^2 = 1 / (2 R Eb/N0)."""
    return np.sqrt(1.0 / (2 * R * 10 ** (ebn0_db / 10)))

def awgn(s, sigma, rng):
    """AWGN - Additive White Gaussian Noise channel. Adds Gaussian noise to the signal s with standard deviation sigma.
    Parameters:
    s (np.ndarray): The input signal array to which noise will be added.
    sigma (float): The standard deviation of the Gaussian noise to be added.
    rng (np.random.Generator): A random number generator instance for generating Gaussian noise.
    Returns:
    np.ndarray: The input signal s with added Gaussian noise.
    """
    return s + sigma * rng.standard_normal(s.shape)

def llr(y, sigma):
    """
    LLR - Log-Likelihood Ratio for BPSK in AWGN channel. Computes the LLR for received symbols y given noise standard deviation sigma.
    L = ln P(y|0)/P(y|1) = 2y/sigma^2. L>0 -> bit 0 more likely.
    In simple terms - take the recieved symbol y, and divide it by the noise variance (sigma^2), then multiply by 2. 
    This gives a measure of how likely it is that the transmitted bit was a 0 or a 1.
    For example: (0 0 1 1) -> (1 1 -1 -1) -> (0.5 0.5 -0.5 -0.5) -> (2 2 -2 -2) -> (0 0 1 1)
    """
    return 2.0 * y / sigma**2