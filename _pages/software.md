---
permalink: /software/
title: "Software"
author_profile: true
---

Inferring what produced a gravitational-wave signal requires comparing detector data with millions of model waveforms. Within the [GW-JAX Team](https://github.com/GW-JAX-Team), we develop GPU-accelerated packages in [JAX](https://github.com/jax-ml/jax) (Jim, ripple, flowMC and JAXNRSur) that run on both CPUs and GPUs and support automatic differentiation. I also contribute to nullpol, a package for testing general relativity with gravitational-wave polarisations.

## [Jim](https://gw-jax-team.github.io/Jim/)

A Bayesian parameter-estimation toolkit that infers the properties of a gravitational-wave source, such as the masses, spins and distance of merging black holes or neutron stars. It combines waveforms from ripple with GPU-accelerated samplers such as flowMC, evaluating thousands of waveforms in parallel.

[Documentation](https://gw-jax-team.github.io/Jim/) · [Code](https://github.com/GW-JAX-Team/Jim)
{: .software-links}

## [ripple](https://gw-jax-team.github.io/ripple/)

Waveform models for gravitational waves written as differentiable JAX functions, ranging from fast post-Newtonian approximations to models with precessing spins, higher-order modes and neutron-star tidal effects. Because they run on GPUs and provide gradients, they can be used directly in gradient-based inference methods.

[Documentation](https://gw-jax-team.github.io/ripple/) · [Code](https://github.com/GW-JAX-Team/ripple)
{: .software-links}

## [flowMC](https://gw-jax-team.github.io/flowMC/)

A Markov chain Monte Carlo sampler that uses a normalising flow, a type of neural network, to learn the shape of the target distribution and propose global jumps. This allows it to sample multimodal or high-dimensional distributions efficiently with minimal tuning. It is a general-purpose sampler applicable to any differentiable probabilistic model, not just gravitational-wave inference.

[Documentation](https://gw-jax-team.github.io/flowMC/) · [Code](https://github.com/GW-JAX-Team/flowMC)
{: .software-links}

## [JAXNRSur](https://gw-jax-team.github.io/JAXNRSur/)

Numerical-relativity surrogate waveforms in JAX. Surrogates are fast models built from supercomputer simulations of merging black holes and are among the most accurate waveforms available; JAXNRSur brings them to GPUs with automatic differentiation.

[Documentation](https://gw-jax-team.github.io/JAXNRSur/) · [Code](https://github.com/GW-JAX-Team/JAXNRSur)
{: .software-links}

## [nullpol](https://isaac-cf-wong.github.io/nullpol/)

A framework for testing whether gravitational waves carry polarisations beyond the two allowed by general relativity, without assuming a specific alternative theory. Built on Bilby, it is used for the polarisation analysis in LIGO-Virgo-KAGRA tests of general relativity.

[Documentation](https://isaac-cf-wong.github.io/nullpol/) · [Code](https://github.com/isaac-cf-wong/nullpol)
{: .software-links}
