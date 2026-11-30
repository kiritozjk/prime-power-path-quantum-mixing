# Exact uniform average mixing on paths with p^a-1 vertices

Jingkun Zhang (张景焜), Independent Researcher, ORCID [0009-0002-5055-2527](https://orcid.org/0009-0002-5055-2527). Astra/Codex contributed the candidate proof and rational interval certificate; ChatGPT contributed independent mathematical rederivation, the support bound and smooth-density corollary, verification and manuscript preparation. Public research note v0.1; not peer reviewed, global novelty not certified.

## Result and scope

For an odd prime p and integer a>=2, let q=p^a and n=q-1. On the unweighted open path P_n with adjacency matrix A, there is a single finite probability distribution on nonnegative readout times for which the expected entrywise squared modulus of exp(itA) is J/n. This holds simultaneously for every single-site initial state.

- Exact integer relations of the odd-mode frequencies; a finite character distribution combined with positive Haar measure; exact realization by real times using relative interiors of convex sets.
- At most n^2/4+1 times suffice (an upper bound, not a minimum).
- There also exists a smooth compactly supported probability density on positive readout times giving exact mixing.
- For P8, 17 specified times up to 16 suffice. Exact weights are defined by a linear system and certified strictly greater than 0.016 by rational interval arithmetic. The printed rounded weights are not the exact certificate.

This is a positive-family result for randomized average mixing, not instantaneous mixing, a complete classification, a general bound on maximum waiting time, or a solution of the unrelated rank-two finiteness problem. No experimental hardware validation. The external question is documented by Coutinho and Guo, [DOI 10.1515/spma-2024-0025](https://doi.org/10.1515/spma-2024-0025), Section 4.2. The accessible abstract of Kang [arXiv:2609.14463](https://arxiv.org/abs/2609.14463) lists other positive and negative families. Full-text overlap and global priority have not been certified. Known spectral moments, torus methods, the Godsil path formula and standard convex analysis are credited.

## Files

- [Research manuscript PDF](A04_prime_power_mixing_v0.1.pdf)
- [Complete reproducibility ZIP](A04_prime_power_mixing_v0.1.zip): editable LaTeX, figures, figure generation code, exact certificate, supplementary audit, checks and prior-art note.
- [Full proof companion](proof.md)
- [P8 rational interval certificate](verify_p8_times.py) (Python standard library)
- [Supplementary algebraic and numerical audit](audit_A04_prime_power.py) (NumPy and SymPy)
- [Chinese summary](README_CN.md), [artifact registry](ARTIFACTS.md), [scoped licenses](LICENSE.md)

## Reproduce

Run `python verify_p8_times.py` and `python audit_A04_prime_power.py`. The recorded checks certify the P8 positive weights and six sample prime powers' relation and label constructions. The rounded-weight numerical propagation error is about 4.75e-11; it is only a sanity check, not an exact proof. Extract the ZIP for LaTeX and figure-generation instructions.

The two public binary files have been retrieved and SHA-256 verified against the frozen originals. Historical private-draft wording is retained in the exact frozen files; public release and scoped licensing were subsequently authorized on November 30, 2026. Version 0.1 is published on Zenodo: [10.5281/zenodo.24683245](https://doi.org/10.5281/zenodo.24683245). The integration and actual record pages confirm the version DOI, creator/ORCID, title, date, open software classification, licensing and AI contribution disclosure. Zenodo lists a separate ZIP archive; independent verification of its downloaded bytes remains pending.
