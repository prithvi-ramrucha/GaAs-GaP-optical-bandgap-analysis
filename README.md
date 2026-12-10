
# Optical Band Gap Analysis of GaAs and GaP

This project investigates the temperature dependence of undoped crystalline Gallium Arsenide (GaAs) and Gallium Phosphide (GaP) semiconductors band gap energies between 290 K and 140 K using optical transmission spectroscopy. Transmission spectra were collected using an Ocean Optics USB2000+ spectrometer and a liquid-nitrogen-cooled cryostat. Python was used to process experimental data, calculate absorption spectra and determine band gap energies.

<img width="803" height="529" alt="image" src="https://github.com/user-attachments/assets/7e8dc94f-d7d1-40d6-b0c7-30e8b3984f83" />

## Methodology

Rather than using conventional Tauc plots or sigmoid curve fitting to determine the optical band gap, this investigation employed an alternative approach based on the derivative of the transmission spectrum. The band gap energy was identified at the photon energy corresponding to the maximum gradient of the transmission spectrum,

$$ \left[\frac{dT}{d(\hbar\omega)}\right]_{\hbar\omega \approx E_g}
\max\left[\frac{dT}{d(\hbar\omega)}\right] $$

Photon energy was calculated from the measured wavelength,

$$ \hbar\omega = \frac{hc}{\lambda} $$

The approach exploits the rapid change in optical transmission at the semiconductor absorption edge. By locating the maximum derivative, the band gap can be extracted without manually selecting fitting regions or relying on assumptions about the functional form of the absorption edge. The numerical derivative was smoothed using a Savitzky–Golay filter to reduce noise and improve the identification of its maximum. This method offered two key advantages over conventional approaches:

- **Reduced fitting bias:** Avoided the subjective selection of energy ranges required for linear fitting in Tauc plots and nonlinear curve fitting.
- **Experimental robustness:** Provided a convenient method that was less susceptible to measurement errors in the transmission data.

It was particularly useful when analysing the temperature-dependent spectra, where the absorption edge shifted with temperature and the fitting region would otherwise need to be repeatedly adjusted.

## Key Results

| Semiconductor | Band Gap at 290 K |
|---|---:|
| GaAs | 1.39 ± 0.01 eV |
| GaP | 2.26 ± 0.02 eV |

The measured band gaps demonstrated general agreement with published literature. The derivative of transmission with respect to photon energy provided an effective alternative to conventional curve-fitting approaches for identifying the absorption edge. Both semiconductors exhibited an approximately linear increase in band gap energy as temperature decreased from 290 K to 140 K. Empirical relationships were obtained to describe this temperature dependence.
