from fractions import Fraction
import numpy as np


def invert_2x2_fractional(M):
    """2x2 ölçegli drob matrisany analitiki takyklykda tersine öwürmek."""
    det = M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0]
    if det == 0:
        raise ValueError("Matrisanyň determinanty nola deň, teswiri ýok!")
    inv_det = Fraction(1, det)
    return np.array(
        [
            [M[1, 1] * inv_det, -M[0, 1] * inv_det],
            [-M[1, 0] * inv_det, M[0, 0] * inv_det],
        ],
        dtype=object,
    )


def frobenius_block_inversion(A11, A12, A21, A22):
    """Frobenius algoritmini ulanyp uly matrisany wektorizirlenen bloklar arkaly öwürmek."""
    A11_inv = invert_2x2_fractional(A11)
    Theta = A21 @ A11_inv
    D = A22 - (Theta @ A12)
    B22 = invert_2x2_fractional(D)
    B12 = -A11_inv @ A12 @ B22
    B21 = -B22 @ Theta
    B11 = A11_inv - (B12 @ Theta)
    return np.block([[B11, B12], [B21, B22]])


def interp_fixed(y_arr, x1, h, x):
    """Hemişelik h ädimli tor boýunça çyzykly interpolýasiýa."""
    m = int((x - x1) // h)
    return (y_arr[m] * ((x1 + (m + 1) * h) - x) + y_arr[m + 1] * (x - (x1 + m * h))) / h


def interp_variable(x_arr, y_arr, z):
    """Üýtgeýän ädimli erkin tor boýunça çyzykly interpolýasiýa."""
    for i in range(len(x_arr) - 1):
        if x_arr[i] <= z <= x_arr[i + 1]:
            den = x_arr[i + 1] - x_arr[i]
            return (y_arr[i] * (x_arr[i + 1] - z) + y_arr[i + 1] * (z - x_arr[i])) / den
    raise ValueError("Nokat çäkden daşda!")
