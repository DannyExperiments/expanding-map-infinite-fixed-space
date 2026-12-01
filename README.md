# The Wasserstein derivative of an expanding map

[![Partial Lean verification](https://github.com/DannyExperiments/expanding-map-infinite-fixed-space/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/expanding-map-infinite-fixed-space/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/expanding-map-infinite-fixed-space/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/expanding-map-infinite-fixed-space/actions/workflows/pdf.yml) [![Repository verification](https://github.com/DannyExperiments/expanding-map-infinite-fixed-space/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/expanding-map-infinite-fixed-space/actions/workflows/verify.yml) [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24720046-blue)](https://doi.org/10.5281/zenodo.24720046)

For a positive-dimensional closed Riemannian manifold, a $C^2$ expanding map preserving a probability with positive $C^1$ density has an infinite-dimensional fixed space on the Wasserstein tangent. A local inverse-sheet difference and an adapted norm give an open disk of infinite-multiplicity eigenvalues.

[Paper](paper/main.pdf) · [Proof](proof/PROOF.md) · [Original question](https://arxiv.org/pdf/2609.00451v1#page=52) · [Literature review](audits/LITERATURE.md)

## Illustrated example

![Animated mathematical illustration](figures/guide.gif)

[Interactive guide](figures/guide.html)

The lower square is the same coordinate ball under either inverse branch. The upper squares are two disjoint sheets. Pulling back a gradient field from the base gives identical data on them. A potential supported on one sheet distinguishes the two.

## Verification

Lean checks the inverse-branch cancellation identity and the arithmetic for reindexing a finite weighted norm sum. [Reproducibility](REPRODUCIBILITY.md) · [Evidence](CLAIMS_EVIDENCE_MATRIX.md) · [Status](STATUS.md)
