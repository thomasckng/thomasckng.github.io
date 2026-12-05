---
permalink: /software/
title: "Software"
author_profile: true
---

Working out what produced a gravitational-wave signal means comparing the data with millions of model waveforms. Jim, ripple, flowMC and JAXNRSur, from the [GW-JAX Team](https://github.com/GW-JAX-Team), do this on GPUs. They are written in [JAX](https://github.com/jax-ml/jax), so the same code runs on CPUs and GPUs, and every model can be differentiated automatically. nullpol uses the signals to test general relativity.

## [Jim](https://gw-jax-team.github.io/Jim/)

A toolkit for Bayesian parameter estimation: from a signal, it infers the properties of its source, such as the masses, spins and distance of the black holes or neutron stars. It pairs the waveforms from ripple with GPU samplers, including flowMC, nested sampling and sequential Monte Carlo, so many waveforms are evaluated in parallel.

[Documentation](https://gw-jax-team.github.io/Jim/) · [Code](https://github.com/GW-JAX-Team/Jim)
{: .software-links}

## [ripple](https://gw-jax-team.github.io/ripple/)

Gravitational-wave waveform models written as differentiable JAX functions, from fast post-Newtonian approximations to models with precessing spins, higher-order modes and neutron-star tides. Because they run on GPUs and give gradients, they can be used directly in modern inference methods.

[Documentation](https://gw-jax-team.github.io/ripple/) · [Code](https://github.com/GW-JAX-Team/ripple)
{: .software-links}

## [flowMC](https://gw-jax-team.github.io/flowMC/)

A Markov chain Monte Carlo sampler that learns the shape of the distribution it explores with a normalising flow, a type of neural network, and uses it to propose large jumps. This helps with distributions that have several peaks or many dimensions, with little tuning. It works for any probabilistic model, not only gravitational waves.

[Documentation](https://gw-jax-team.github.io/flowMC/) · [Code](https://github.com/GW-JAX-Team/flowMC)
{: .software-links}

## [JAXNRSur](https://gw-jax-team.github.io/JAXNRSur/)

Numerical-relativity surrogate waveforms in JAX. Surrogates are fast models built from supercomputer simulations of merging black holes, and are among the most accurate waveforms available; JAXNRSur makes them run on GPUs and gives their gradients.

[Documentation](https://gw-jax-team.github.io/JAXNRSur/) · [Code](https://github.com/GW-JAX-Team/JAXNRSur)
{: .software-links}

## [nullpol](https://isaac-cf-wong.github.io/nullpol/)

Tests whether gravitational waves carry polarisations beyond the two allowed by general relativity, without assuming a particular alternative theory. Built on Bilby, it is used for the polarisation test in the LIGO-Virgo-KAGRA tests of general relativity.

[Documentation](https://isaac-cf-wong.github.io/nullpol/) · [Code](https://github.com/isaac-cf-wong/nullpol)
{: .software-links}
