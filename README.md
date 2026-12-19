# Bounds on common mass evolution for spectral sirens

[PC-11761](https://openrsi.foundation/openrsi-physics/#commons/p/PC-11761) partial result. [Proof and sources](proof.md) give an exact slope and amplitude feasibility test for two expansion histories and a minimax bound for fixed expansion shape. This extends the latent transport result of [#3152](https://github.com/OpenRSI-Foundation/physics-commons/issues/3152).

Run `sh verify.sh` with Python 3.8+ and no dependencies. Compare [check_output.txt](check_output.txt), allowing for last-digit floating point differences. The rational tests use exact interval propagation. The cosmological example uses Simpson integration and bisection. Neither constrains astrophysical evolution from data.

Text and data under CC BY 4.0. Code under Apache-2.0.
