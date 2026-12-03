# encoder.py
# This module contains functions that gett bits message and encodes it using polar codes into codeword.
import numpy as np

def insert_frozen(u, frozen_mask):
    """Place K bits to the non-frozen positions; frozen = 0.
    Parameters:
    u (np.ndarray): The input array of K bits to be placed in the non-frozen positions.
    frozen_mask (np.ndarray): A boolean array indicating which positions are frozen (True) and which are not (False).
    Returns:
    np.ndarray: An array of size N with the K bits from u placed in the non-frozen positions, and zeros in the frozen positions.
    """
    v = np.zeros(u.shape[:-1] + (frozen_mask.size,), dtype=np.uint8) // Create an array of zeros with the same shape as u, but with the last dimension equal to the size of frozen_mask
    v[..., ~frozen_mask] = u // Place the K bits from u into the non-frozen positions of v
    return v

def polar_encode(masked_bits):
    """x = v · F^{⊗n} (mod 2), butterfly form. Works on (N,) or (frames, N).
    Parameters:
    v (np.ndarray): The input array of size N (or frames, N) containing the bits to be encoded.
    Returns:
    np.ndarray: The encoded array of size N (or frames, N) after applying the polar transformation.
    """
    encoded_msg = masked_bits.copy()
    N = encoded_msg.shape[-1] // N is the length of the last dimension of x, which represent the number of bits to be encoded.
    half = 1
    while half < N:
        encoded_msg = encoded_msg.reshape(encoded_msg.shape[:-1] + (N // (2 * half), 2, half)) // Reshape the array to prepare for the butterfly operation
        encoded_msg[..., 0, :] ^= encoded_msg[..., 1, :]          # upper ^= lower
        encoded_msg = encoded_msg.reshape(encoded_msg.shape[:-3] + (N,))
        half *= 2
    return encoded_msg



"""
numpy funcitions used in the code:
- np.zeros(shape, dtype): Create an array of zeros with the specified shape and data type   
- np.copy(): Create a copy of an array
- np.reshape(): Reshape an array to a new shape without changing its data, for example, changing a 1D array to a 2D array, [1, 2, 3] -> [[1, 2], [3]]
- np.ndarray.shape: Get the shape of an array, for example, (3, 4) means 3 rows and 4 columns
(N // (2 * half), 2, half) - taking the last dimension of the array and reshaping it into three dimensions, 
where the first dimension is N divided by (2 * half), the second dimension is 2, and the third dimension is half.
This is done to prepare for the butterfly operation in the polar encoding process.
"""