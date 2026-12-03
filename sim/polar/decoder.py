#decoder.py - Polar code decoder
import numpy as np

def f(a, b):
    """Min-sum check node: LLR of (x1 XOR x2)."""
    return np.sign(a) * np.sign(b) * np.minimum(np.abs(a), np.abs(b))

def g(a, b, u):
    """Variable node: LLR of x2, given the decided partial sum u."""
    return b + (1 - 2 * u.astype(np.float64)) * a

def sc_decode(L, frozen):
    """Successive Cancellation. L: (frames, N) LLRs, frozen: (N,) bool.
    Returns (v_hat, x_hat): decided bits and their re-encoded codeword."""
    N = L.shape[-1]
    if N == 1:                                   # leaf = one bit decision
        if frozen[0]:
            v = np.zeros(L.shape, dtype=np.uint8)
        else:
            v = (L < 0).astype(np.uint8)
        return v, v
    h = N // 2
    L1, L2 = L[..., :h], L[..., h:]
    v1, x1 = sc_decode(f(L1, L2), frozen[:h])      # left child first
    v2, x2 = sc_decode(g(L1, L2, x1), frozen[h:])  # right uses left's decision
    return np.concatenate([v1, v2], -1), np.concatenate([x1 ^ x2, x2], -1)