# Exact Frobenius Block Inversion and Piecewise Linear Interpolation

Companion Python and NumPy module for the sole-authored manuscript:

> Aýkäbe Rahymowa (2026). "Optimizing Classical Algorithms of Computational Mathematics Through Modern Digital Technologies" (*Hasaplaýyş matematikanyň nusgawy algoritmlerini döwrebap sanly tehnologiýalar arkaly amatlaşdyrma*). Submitted to *Ýaşlaryň ylmy we tehnikasy* (*Science and Technology of Youth*). [in Turkmen].

## Contents

* `invert_2x2_fractional(M)` — Analytic 2×2 matrix inversion using `fractions.Fraction` to eliminate floating-point rounding drift.
* `frobenius_block_inversion(A11, A12, A21, A22)` — Block-wise inversion of a 4×4 matrix via the Schur complement `D = A22 - A21 @ inv(A11) @ A12` and `np.block`.
* `interp_fixed(y_arr, x1, h, x)` — Direct index lookup `O(1)` piecewise linear interpolation on a uniform grid with step `h`.
* `interp_variable(x_arr, y_arr, z)` — Piecewise linear interpolation on a non-uniform grid `x_arr`.

## Requirements

* Python 3.x
* `numpy`
