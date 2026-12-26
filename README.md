# Child-Langmuir UHV Breakdown — Decoupled Temporal Simulation

This component implements a non-linear electrodynamic simulation for the transient evaluation of ultra-high vacuum (UHV) breakdown variables based on the **Child-Langmuir Law**. It computes the decoupled profiles for both interelectrode voltage decay and ionic current injection during the adiabatic plasma torch expansion phase of a Tungsten (W) ion arc emitter.

## 📊 Visual Output

The script generates a side-by-side comparative layout illustrating the synchronized breakdown dynamics:
* **Panel A (Dielectric Voltage Drop Profile):** Tracks the continuous theoretical voltage decay \(V(t)\) from the initial \(50\text{ kV}\) potential over time, marking the critical transit milestone at \(\tau = 383\text{ ns}\).
* **Panel B (Ionic Current Injection Profile):** Models the non-linear dynamic surge and rapid collapse of the arc current \(I_{\text{arc}}(t)\) as the interelectrode gap approaches zero under the expansion limits.

## 🛠️ Technical Details & Specifications

* **Mathematical Foundations:** Evaluates non-linear geometric and circuit-dependent terms combining initial machine voltage (\(V_0 = 50\text{ kV}\)), a millimetric gap distance (\(d = 1.6315\text{ mm}\)), an adiabatic expansion velocity (\(c_{\text{exp}} \approx 4,252\text{ m/s}\)), and a Leyden jar filter storage (\(C_{\text{filtro}} = 100\text{ pF}\)).
* **Core Dependencies:** `numpy`, `matplotlib`.
* **Execution Paradigm:** Processes an exact analytical matrix array spanning an equidistant 1000-point time grid to avoid singular floating-point values near the expansion threshold boundary.

## Quick Start

1. Ensure you have the dependencies installed:
```bash
pip install numpy matplotlib
```

2. Run the computational simulation script:
```bash
python child_langmuir_uhv_breakdown_simulation.py
```

## ⚖️ Legal Notice & Institutional Disclaimer

### Copyright & Intellectual Property
**Second Edition: Expanded and Revised**
© 2026, Javier Hidalgo Fernández. All rights reserved.
**ISBN:** 979-81-5319-284-0 
**D.L.:** CO 2406-2026

Without the written authorization of the copyright holder, the reproduction of this work, in whole or in part, is strictly prohibited. This explicitly includes the extraction, isolation, translation, or reuse for commercial purposes of the all-original Python source code scripts, and technical illustrations.

### Institutional Disclaimer & Academic Independence Statement
This academic work is an independent development that builds upon the public solution to the “Week 15: Maximal gravity” problem authored by David Morin (Department of Physics, Harvard University) on December 23, 2002. The simulations and adaptations to the electric field presented herein were designed, coded, and executed independently using Python, without the intervention of the original author.  This publication is an independent academic endeavor and is not affiliated with, sponsored by, or endorsed by David Morin or Harvard University.

### Digital Registry & Indexing
This volume and its associated technical supplements are officially registered in the **Safe Creative** international copyright registry under the verification tracking code: `2612208007842`. 

In strict compliance with global Open Science paradigms, the preliminary research manuscripts, source datasets, and executable computational models linked to this monograph are permanently archived and indexed for scholarly review across international scientific repositories, including **Zenodo (CERN)** and the **ResearchGate Scientific Network**.

* **Zenodo (CERN):** *https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Hidalgo%20Fern%C3%A1ndez%2C%20Javier%22&l=list&p=1&s=10&sort=bestmatch*

* **ResearchGate:**
*https://www.researchgate.net/profile/Javier-Hidalgo-Fernandez-2*

## 📄 Open-Source Code License

The computational Python source code contained in this repository is distributed openly under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0)**.

Under the explicit legal provisions of this Creative Commons framework:
* **Attribution (BY):** You must give appropriate credit, provide a link to the license, and indicate if changes were made.
* **Non-Commercial (NC):** You may not use this material or the underlying source code for commercial purposes, commercial distributions, or direct financial gain.
* **No-Derivatives (ND):** If you remix, transform, or build upon the material, you may not distribute the modified material or derivative source code.
