# Jetson Thermal Metric — Sealed IP67 Box Thermal Methodology

Free-convection sizing methodology for a sealed 100 W Jetson AGX Orin box on a vibratory
roller, plus the area-loading metric $M = Q/(A_{wetted}\,\Delta T_{allow})$ that places it
against nine commercial fanless box PCs.

- [`metric.py`](metric.py) — computes M and W/L from [`products.csv`](products.csv), prints the
  ranked table, and writes [`ranked.md`](ranked.md).
- The methodology below is the binding method page; project-record files it cites
  (`thermal_v1.md`, `thermal_orientation_v1.md`, …) are internal Crewline documents and are
  not included in this repository.

---

A sealed IP67 box on a vibratory roller has exactly two exits for heat: the outer skin, by buoyant air motion and thermal radiation, and the mounting ears, by conduction into machine steel. There is no third path — no airflow crosses the gasket, and in Austin parked sun the outside air starts at a 48 °C equivalent (45 °C ambient plus the verified +3 K solar residue). This page is the binding method for sizing that skin: the resistance chain from silicon junction to outside air, the natural-convection and radiation correlations with the validity limits that decide when each may be used, the fins-up base mount worked end to end at the kit's own fin deck, the area-loading metric that places the box against the commercial fanless field, and the sealed-soak protocol that correlates all of it against reality. The governing rule: a heat-transfer coefficient assumed instead of computed is a dead Orin in July — every h on this page is either derived from a linked correlation inside its stated validity range, or named DERIVED and carried with the band the soak must retire.

**Rules the methodology holds everywhere**

- Every equation traces to a linked source. The two empirical orientation factors that have no closed-form source (the fins-down and fins-up array derates) are named DERIVED, anchored to the project ledger of record, and carry ±30 % bands that ride through to the verdict — bands are never averaged away.
- Radiation is never omitted and never double-booked. In the natural-convection regime it carries 25–50 % of the load ([Incropera Ch. 13](https://www.wiley.com/en-us/Fundamentals+of+Heat+and+Mass+Transfer,+8th+Edition-p-9781119353881), [Electronics Cooling 2024](https://www.electronics-cooling.com/2024/02/calculation-corner-a-simple-method-for-estimating-radiation-heat-transfer/)); fin fields radiate as their projected envelope because channel faces see each other, not the surroundings; exchange with a real facing surface uses the two-surface effective emissivity, never a blackbody sink. Bright aluminum (ε ≈ 0.05–0.1) is refused as an exterior finish — the white paint's ε 0.9 is load-bearing on roughly 30 % of total conductance.
- No fin gap tighter than the optimum spacing S_opt for the governing length — and the governing length is the buoyant escape path, which the mount orientation sets, not the drawing. The same 7 mm gap is a 40 mm chimney in one attitude and a 266 mm chimney in another, and the difference is a factor of nearly four in h.
- Fail conservative on orientation: any surface or array facing down takes its literature derate; no correlation derived for vertical flow is ever applied to a down-facing field, and a vertical-flow correlation applied to an up-facing field is carried DERIVED with its band — the attitude exemption runs both ways.
- Unverified conduction paths are booked at zero. Ear-to-steel conduction is the one lever big enough to flip a passive verdict, and it is instrumented at the soak, never pre-credited — the member temperature question cuts both ways.
- Air properties at the film temperature T_f = (T_s + T_∞)/2, one iteration on the surface-temperature guess: the ¼-power laws make a ±5 K error in ΔT worth under 4 % in h ([Simons 2001](https://www.electronics-cooling.com/2001/08/simplified-formula-for-estimating-natural-convection-heat-transfer-coefficient-on-a-flat-plate/)), so two passes converge.
- The soak is the arbiter. No paper pass releases a thermal claim; the fan-off excursion at the end of the sealed soak is what retires the dominant model band.

# What's the method

Five stages, each a section below, chained in order: the budget walks backward from the junction limit to a required exterior resistance; the correlation set supplies every coefficient the exterior model needs; the worked sizing applies the chain to the kit's fin deck in the fins-up base-mount attitude; the comparison metric checks the result against what free air physically supplies and against nine commercial fanless boxes; and the test plan states the measurements that convert the model into a verdict.

1. **The resistance chain — junction to outside air**: every series resistance, its equation, and its value in this box.
2. **The correlation set and its validity limits**: Churchill–Chu, McAdams, Elenbaas, Bar-Cohen–Rohsenow, the cavity conduction floor, and radiation with view factors.
3. **The fins-up base mount, worked end to end**: budget, skin check, S_opt recompute at both governing lengths, exterior ledger, verdict.
4. **The comparison metric and the commercial field**: the area-loading metric M, nine scored products, and where this box lands.
5. **Test correlation — the sealed soak**: gates, protocol corrections, and the ledger inversion that retires the model bands.

# The resistance chain — junction to outside air

Heat leaves a junction through a strict series path — junction to case, case to sink through the interface, spreading through the base metal, out the fin array, and across the air films — and the whole design reduces to bookkeeping on that chain ([ADI MT-093](https://www.analog.com/media/en/training-seminars/tutorials/mt-093.pdf)):

$T_J = T_A + P \cdot \theta_{JA}$, with $\theta_{JA} = \theta_{JC} + \theta_{CS} + \theta_{SA}$

The methodology of this page supplies the last term: $\theta_{SA} = 1/(\eta_o h A_t + h_r A_{env})$ — fin-side convection and envelope radiation in parallel. The kit's binding budgets, carried from the heat map through the corrected ledger (thermal_v1 §2), are R_ext ≤ 0.16 °C/W passive and ≤ 0.22 °C/W with the P11 fan, at Q = 100 W internal and the 48 °C Austin equivalent.

### Junction to case

θ_JC is the module vendor's number and is not designable here. The Orin's thermal-transfer plate — the TTP, the module's machined case surface — is the boundary of record: the internal spine from TTP to sink base is booked at +9 K at the kit's power split, and the TTP gate is 80 °C per TDG-10943-001. The budget workflow — allowed T_J down to a required °C/W — is the [Altium heatsink-sizing walkthrough](https://www.youtube.com/watch?v=-GWCnSB8s8o) run in reverse order.

### Case to sink — joints and films

A bolted interface carries either a thermal-interface-material (TIM) film, $\theta_{CS} = t/(k_{TIM} A)$, or a dry contact conductance h_c ([MT-093](https://www.analog.com/media/en/training-seminars/tutorials/mt-093.pdf), [TI AN-2020](https://www.ti.com/lit/an/snva419c/snva419c.pdf)). In this box the classic sink joint is absent by construction: the fins are integral, machined from the billet, so contact resistance at the fin root is genuinely zero — the TIM question lives at the module pedestal, inside the +9 K spine. The dry joint that matters is at the ears: bare aluminum on steel runs h_c ≈ 7 500–8 000 W/m²K at ≥ 10 MPa contact pressure, and one 75 µm paint film destroys it — $h_{paint} = k/t = 0.3/75\times10^{-6} = 4\,000\ W/m^2K$ in series roughly halves the ear-conduction lever, which is why ear undersides and pad faces stay bare chem-film, never painted.

### Spreading in the base

Heat enters the 10 mm 6061 floor over the pedestal and DCM footprints and must travel laterally to fins up to 120 mm away. The spreading length — the distance over which a fin-loaded plate stays effective — is $\lambda = \sqrt{k\,t/h_e}$, and h_e is the heat loss per unit base area with fin augmentation, so it is set by the attitude's own channel h. Fins-up — the worked attitude of this page — the deck runs h_e ≈ 37 W/m²K ((0.762/0.0894) × the 4.37 W/m²K net channel coefficient), giving $\lambda = \sqrt{167 \times 0.010 / 37} \approx 0.21\ m$; the farthest fins sit 0.12 m out, and outlying-fin effectiveness converges at ≈ 0.91. That factor is applied as ×0.91 on the fin-channel ledger row below — −0.30 W/K, in the arithmetic, not a footnote. (The fins-down attitude's lighter base loading, h_e ≈ 22, gives λ ≈ 0.28 m and effectiveness ≈ 0.93.) Conduction mathematics per [Kraus & Bar-Cohen](https://www.wiley.com/en-us/Design+and+Analysis+of+Heat+Sinks-p-9780471017554).

### The fin array

A fin only works where it stays hot. For a straight rectangular fin of thickness t and height b ([Kraus & Bar-Cohen](https://www.wiley.com/en-us/Design+and+Analysis+of+Heat+Sinks-p-9780471017554); [Incropera Ch. 3](https://www.wiley.com/en-us/Fundamentals+of+Heat+and+Mass+Transfer,+8th+Edition-p-9781119353881)):

$m = \sqrt{2h/(k_{fin} t)}$, $\eta_f = \tanh(m L_c)/(m L_c)$ with $L_c = b + t/2$, and array efficiency $\eta_o = 1 - (N A_f/A_t)(1-\eta_f)$, giving $R_{sink} = 1/(\eta_o h A_t)$.

At the kit's worst case — fins-up channel h 4.9, 3 mm 6061, k 167 — $m = \sqrt{2\times4.9/(167\times0.003)} = 4.4\ m^{-1}$, mL_c = 4.4 × 0.0415 = 0.18, η_f = 0.989. Every fin in the trade space runs over 99 % efficient: 3 mm 6061 is effectively isothermal at natural-convection h. The least-material optimum $m b \approx 1.4192$ ([Kraus & Bar-Cohen](https://www.wiley.com/en-us/Design+and+Analysis+of+Heat+Sinks-p-9780471017554)) puts the thermodynamic height ceiling at b = 1.42/4.4 ≈ 0.32 m — an order of magnitude above the 40 mm fins, so fin height in this design is capped by envelope and machining, never by efficiency. Derivations from first principles in the [NPTEL heat-sink lecture](https://www.youtube.com/watch?v=uPzIOt1kaXM).

### The air films — convection and radiation in parallel

The final resistance is the air film, and it is two parallel paths. Convection h comes from the correlation set below. Radiation is linearized so it can sit in the same resistance network ([Incropera Ch. 13](https://www.wiley.com/en-us/Fundamentals+of+Heat+and+Mass+Transfer,+8th+Edition-p-9781119353881)):

$h_r = \varepsilon\sigma(T_s+T_{sur})(T_s^2+T_{sur}^2) \approx 4\varepsilon\sigma\bar{T}^3 = 4 \times 0.9 \times 5.67\times10^{-8} \times 333^3 = 7.54\ W/m^2K$

at ε 0.9 (white paint) and a 333 K mean film — the same order as the convection coefficient itself, which is why fanless designs that omit radiation are wrong by a third to a half. The blackbody coefficient $h_r^\circ = 4\sigma\bar{T}^3 = 8.38\ W/m^2K$ is the form every ledger radiation row multiplies by exactly one emissivity (ε, ε_app, or a two-surface ε_eff) — an emissivity never appears twice in one booking. All air properties at the 330 K film temperature: k 0.0285 W/m·K, ν 1.89×10⁻⁵ m²/s, α 2.69×10⁻⁵ m²/s, β 1/330 K⁻¹, Pr 0.70 (property tables per the [Handbook of Heat Transfer](https://www.accessengineeringlibrary.com/content/book/9780070535558)).

# The correlation set and its validity limits

### The governing group

Everything buoyant is governed by the Rayleigh number ([Incropera Ch. 9](https://www.wiley.com/en-us/Fundamentals+of+Heat+and+Mass+Transfer,+8th+Edition-p-9781119353881)) — the ratio of buoyant driving to viscous-plus-diffusive damping over a characteristic length L:

$Ra_L = g\beta(T_s - T_\infty)L^3/(\nu\alpha)$

Choosing L honestly is most of the craft: it is the flow path the buoyant air actually takes, not the longest dimension on the drawing.

### Vertical plates — Churchill–Chu

For a vertical isothermal plate, valid at all Ra_L ([Incropera Eq. 9.26](https://www.wiley.com/en-us/Fundamentals+of+Heat+and+Mass+Transfer,+8th+Edition-p-9781119353881); the laminar refinement Eq. 9.27 holds for Ra_L ≤ 10⁹, and the equivalent Raithby–Hollands form is in the [Handbook](https://www.accessengineeringlibrary.com/content/book/9780070535558)):

$Nu_L = \{0.825 + 0.387\,Ra_L^{1/6}/[1+(0.492/Pr)^{9/16}]^{8/27}\}^2$

Applied to the bare walls at L = 105 mm: $Ra_L = 9.81 \times (1/330) \times 18 \times 0.105^3/(1.89\times10^{-5} \times 2.69\times10^{-5}) = 1.2\times10^6$, Nu = 17.7, $h = 17.7 \times 0.0285/0.105 = 4.8\ W/m^2K$. Widely spaced fins (gap beyond ≈ 1.7 × S_opt) behave as isolated plates and take this correlation too. For fast iteration the simplified air form $h = 1.42\,(\Delta T/L)^{1/4}$ carries −3 to −6 % error, laminar only ([Simons 2001](https://www.electronics-cooling.com/2001/08/simplified-formula-for-estimating-natural-convection-heat-transfer-coefficient-on-a-flat-plate/), [HeatSinkCalculator](https://www.heatsinkcalculator.com/blog/sizing-heat-sinks-with-a-few-simple-equations/)).

### Horizontal plates — McAdams

Characteristic length is area over perimeter, L_c = A_s/P ([Incropera Eqs. 9.30–9.32](https://www.wiley.com/en-us/Fundamentals+of+Heat+and+Mass+Transfer,+8th+Edition-p-9781119353881); the combined two-surface form is printed in [AN-2020](https://www.ti.com/lit/an/snva419c/snva419c.pdf)):

- Hot surface facing up: $Nu = 0.54\,Ra^{1/4}$ for 10⁴ ≲ Ra ≲ 10⁷, $Nu = 0.15\,Ra^{1/3}$ for 10⁷ ≲ Ra ≲ 10¹¹, Pr ≥ 0.7.
- Hot surface facing down: $Nu = 0.52\,Ra^{1/5}$ for 10⁴ ≲ Ra ≲ 10⁹, Pr ≥ 0.7 — the 1/5-power and the small coefficient make a hot underside worth roughly a third to a half of the topside, depending on Ra (0.49 at this box's operating point: 2.6 against 5.3 W/m²K below); the bottom of a sealed box is the weakest convective surface and is budgeted that way.

Applied fins-up to the tip plane of the deck (L_c = 0.0894/1.204 = 74 mm): Ra = 4.3×10⁵ — inside the ¼-law range — Nu = 0.54 × 25.6 = 13.8, $h = 13.8 \times 0.0285/0.074 = 5.3\ W/m^2K$. Applied to the now down-facing lid (L_c = 79 mm): Ra = 5.3×10⁵, Nu = 0.52 × 13.9 = 7.2, $h = 7.2 \times 0.0285/0.079 = 2.6\ W/m^2K$.

### Fin channels — Elenbaas and the Bar-Cohen–Rohsenow composite

The gap between two heated fins is not a plate: once the two boundary layers meet, the channel throttles to a chimney whose h collapses with gap. [Elenbaas 1942](https://doi.org/10.1016/S0031-8914(42)90053-3) measured this and defined the channel Rayleigh number (the Elenbaas number):

$Ra_S = g\beta\Delta T S^3/(\nu\alpha)$, $El = Ra_S \cdot (S/L)$, $Nu_S = (1/24)\,El\,[1-e^{-35/El}]^{3/4}$, $h = Nu_S k/S$

valid for symmetric isothermal plates wherever the layers can interact — effectively every natural-convection fin array with gaps under about 15 mm. The two limits are built in: El → ∞ recovers the isolated-plate ¼-law, El → 0 gives the fully developed floor Nu = El/24. [Bar-Cohen & Rohsenow 1984](https://doi.org/10.1115/1.3246622) joined the limits into the composite used for every channel number on this page:

$Nu_S = [\,576/El^2 + 2.873/\sqrt{El}\,]^{-1/2}$

Applied at the kit's 7 mm gaps: Ra_S = 9.81 × (1/330) × 18 × 0.007³/(1.89×10⁻⁵ × 2.69×10⁻⁵) = 361. At a 40 mm flow length, El = 361 × 7/40 = 63, Nu = 1.41, **h = 1.41 × 0.0285/0.007 = 5.7 W/m²K**. At a 266 mm flow length the same gap gives El = 361 × 7/266 = 9.5, Nu = 0.37, **h = 1.5 W/m²K — fully developed, mass-flow-limited**. Same metal, same gap, a factor 3.8 in h, decided entirely by which way the air escapes. Worked array examples in [Simons 2002](https://www.electronics-cooling.com/2002/02/estimating-natural-convection-heat-transfer-for-arrays-of-vertical-parallel-flat-plates/).

### Optimum spacing

More fins add area but choke every channel; fewer fins breathe but waste base width. The optimum, from the same paper ([Bar-Cohen & Rohsenow 1984](https://doi.org/10.1115/1.3246622)):

$S_{opt} = 2.71\,[\,g\beta\Delta T/(\nu\alpha L)\,]^{-1/4}$, at which El ≈ 54.3 and $Nu_S(S_{opt}) = 1.31 \Rightarrow h = 1.31\,k/S_{opt}$

with S_max ≈ 1.71 × S_opt the spacing beyond which per-plate transfer stops improving. Over-finning a natural-convection sink actively hurts — the [Qpedia case study](https://www.qats.com/cms/2010/09/08/how-heat-sink-fin-spacing-plays-a-key-role-in-natural-convection-cooling-and-how-you-can-optimize-it/) beat a 35-fin sink at 1.39 °C/W with a 17-fin sink at 1.05 °C/W in near-still air ([companion video](https://www.youtube.com/watch?v=HMKhrfnhmxo)). The kit's numbers are worked in the sizing section below; the standing rule is that pitch 8 (5 mm gaps) is refused everywhere — it gives up 40 % of per-area h at L 40 and merges boundary layers long before any channel exit.

### Closed gaps — the conduction floor

An air gap between parallel surfaces stops convecting below the critical Rayleigh number: for Ra_S < 1708 the gap is pure conduction, Nu = 1, h = k/S ([Incropera Ch. 9](https://www.wiley.com/en-us/Fundamentals+of+Heat+and+Mass+Transfer,+8th+Edition-p-9781119353881); larger vertical cavities take MacGregor–Emery, $Nu = 0.42\,Ra^{1/4}Pr^{0.012}(H/L)^{-0.3}$, valid 10 ≤ H/L ≤ 40, 1 < Pr < 2×10⁴, 10⁴ < Ra < 10⁷ — nominally inapplicable to air at Pr 0.70; a vertical air cavity that needs a number takes an air-validated enclosure correlation instead, ElSherbiny–Raithby–Hollands or Catton per Handbook Ch. 4). Applied to the 10 mm lid-shield standoff: Ra_S = 361 × (10/7)³ ≈ 1 050 < 1708 — the gap conducts, $h = k/S = 0.0285/0.010 = 2.9\ W/m^2K$, and it conducts to the shield, not to ambient. A shield that floats +20 K in sun collapses the driving ΔT to nothing — the corrected lid credit of 0.12 W/K in the ledger of record is this physics, and it is why any shade plate in this design stands at open-sided plume-escape standoff, never at conduction-floor distance.

### Radiation with view factors

Three bookings, all from [Incropera Ch. 13](https://www.wiley.com/en-us/Fundamentals+of+Heat+and+Mass+Transfer,+8th+Edition-p-9781119353881) with the fin-array caveat from [Electronics Cooling 2024](https://www.electronics-cooling.com/2024/02/calculation-corner-a-simple-method-for-estimating-radiation-heat-transfer/):

- A surface viewing large surroundings: $q = \varepsilon\sigma A_s(T_s^4 - T_{sur}^4)$, linearized to h_r = 7.54 W/m²K as above.
- A fin field radiates as its **projected envelope**, not its wetted area — channel faces exchange with each other at zero net. The channel mouths act as a cavity, so the envelope carries an apparent emissivity above the paint's: ε_app ≈ 0.93 over the deck footprint.
- Exchange with a real facing surface is parallel-plate: $\varepsilon_{eff} = 1/(1/\varepsilon_1 + 1/\varepsilon_2 - 1)$ — against ε 0.8 machine steel this gives 1/(1/0.93 + 1/0.8 − 1) = 0.755 for the deck cavity and 1/(1/0.9 + 1/0.8 − 1) = 0.735 for a painted flat. Surroundings hotter than ambient are folded in as a driving fraction F — the ratio of the actual radiative driving ΔT to the base-to-ambient ΔT the ledger is normalized on: shaded steel at ambient +8 K under a 20 K surface rise gives F ≈ 0.5–0.6; sun-soaked mixed surroundings on the wall side give F ≈ 0.65.

### Orientation factors — the two numbers that are not correlations

No published closed form covers a horizontal fin array on a sealed box, and the method refuses to pretend otherwise. Two factors are carried as DERIVED literature bands, anchored in the ledger of record (thermal_v1 §2, thermal_orientation_v1 §0) and each ±30 %:

- **Fins down**: 40–60 % of the same array's vertical performance (Starner–McManus / Aihara-class experiments) — heated channel air stratifies against the hot base and leaves only along the channel axis. The kit's fins-down floor booking of record is h_eff = 2.58 W/m²K at H 40 / pitch 10.
- **Fins up**: ×0.85 of the vertical-channel value at the escape-path length — the factor of record applied to every up-facing field in the orientation ledger. Air heated at the channel floor rises straight out of the open slot; plume interference and feed constriction cost the 15 %.

These two factors carry the largest share of exterior-model uncertainty; the fan-off soak excursion exists to retire them.

# The fins-up base mount, worked end to end

The architecture: the box carried inverted on a base frame — lid facing the frame below, fin deck open to the sky, the four corner ears picking up the frame at what is now the top plane. The frozen fin set is unchanged: 33 floor fins, H_FIN 40, pitch 10 (7 mm gaps), 3 mm thick, full 266 mm runs. Deck wetted area from the geometry itself: $33 \times 2 \times 0.266 \times 0.040 + 32 \times 0.007 \times 0.266 = 0.702 + 0.060 = 0.762\ m^2$, plus 0.034 m² of fin tips and end faces, over a 0.0894 m² envelope footprint.

### The budget

Working the MT-093 chain backward: TMP1075 internal air ≤ 75 °C at the 48 °C equivalent leaves 27 K; the passive internal chain costs +9 K nominal (+13 K bound) from sink base to air, and the binding budgets land at **R_ext ≤ 0.16 °C/W passive, ≤ 0.22 °C/W with the P11 fan, at Q = 100 W** (heat_map §7-1 as carried in thermal_v1). The Orin gate rides one step further down the chain: TTP = sink base + 9 K against the 80 °C TDG limit.

### The skin check — why fins exist

Before any fin is drawn, the bare envelope gets its chance ([design recipe step 2](https://www.wiley.com/en-us/Fundamentals+of+Heat+and+Mass+Transfer,+8th+Edition-p-9781119353881)): body 336 × 266 × 155 gives $A_{env} = 2(0.336\times0.266) + 2(0.336+0.266)\times0.155 = 0.365\ m^2$. The passive budget demands G = 1/0.16 = 6.25 W/K, an average coefficient of $\bar{h} = 6.25/0.365 = 17\ W/m^2K$ — half again beyond the 10–12 W/m²K that convection plus radiation deliver on a bare box. The skin cannot do it; fins are not optional.

### Spacing — S_opt at both governing lengths

The deck's fins run 266 mm. Which length governs depends entirely on attitude, and the optimum spacing must be computed at both before pitch 10 can be judged:

- **At the 266 mm fin run** — the governing length when the box stands on its side and the channels form a vertical chimney: $S_{opt} = 2.71\,[9.81 \times (1/330) \times 18/(1.89\times10^{-5} \times 2.69\times10^{-5} \times 0.266)]^{-1/4} = 2.71/251 = 10.8\ mm$ — an optimum pitch near 14 with 3 mm fins. The as-built 7 mm gap sits 35 % under it: the closed-channel composite falls to h 1.5 (El 9.5, fully developed) — the hard floor — and the on-side booking of record is h_eff 2.8 mid [1.8 … 3.8], lifted off that floor by tip-plane entrainment (thermal_orientation_v1 §3), which is why the on-side attitude barely beats fins-down.
- **At the 40 mm fin height** — the governing length fins-up, because the buoyant escape path is vertical through the channel depth and out the open slot, not along the fin run: $S_{opt} = 2.71\,[9.81 \times (1/330) \times 18/(1.89\times10^{-5} \times 2.69\times10^{-5} \times 0.040)]^{-1/4} = 2.71/403 = 6.7\ mm$, with S_max = 1.71 × 6.7 = 11.5 mm.

**Verdict: pitch 10 is right for the fins-up attitude — carried DERIVED, not as a clean correlation result.** S_opt and the composite behind it are vertical-channel results (Elenbaas and Bar-Cohen–Rohsenow measured buoyancy-parallel plates); applied at the 40 mm escape path of a horizontal up-facing array they take the same out-of-attitude step as the ×0.85 channel derate and carry the same ±30 % band, anchored to the horizontal-array experiments (Starner–McManus / Aihara / Jones–Smith class) behind the orientation factors, with the soak as the release gate. Inside that band the 7 mm gap sits essentially on the 6.7 mm optimum for the 40 mm escape path, and the 266 mm number, which condemns the field as a vertical chimney, does not govern here. One geometry, two verdicts, and the mount decides which one is real: pitch 10 is optimal fins-up (DERIVED ±30 %), 35 % under-spaced on-side.

### Channel h, fin efficiency, and the exterior ledger

Channel coefficient: the vertical-channel composite at the escape-path length, El = 361 × 7/40 = 63 → Nu 1.41 → h 5.7, derated ×0.85 for the fins-up flow pattern: **h_eff = 4.9 W/m²K mid, DERIVED, ±30 % [3.4 … 6.3]** — the dominant uncertainty of this page, exactly as the fins-down band is for the attitude of record. Fin efficiency at this h: η = 0.989 (§ fin array above) — still effectively isothermal. A wall-plume inlet-preheat factor ×0.90 is applied to the deck feed (the wall fields exhaust upward past the deck edges, so their exhaust and a clean deck inlet cannot both be booked) — DERIVED, milder than the 0.85 deck-gap factor because most of the fins-up feed descends from clear air above. The base-spreading effectiveness ×0.91 from the resistance chain above completes the row.

| Surface | A (m²) | h basis (W/m²K) | G (W/K) |
|---|---|---|---|
| Fin channels, convection | 0.762 | 4.9 × η 0.99 × 0.90 preheat × 0.91 spreading — composite at (s 7, L 40) × 0.85 fins-up, DERIVED | 3.03 |
| Fin tips + end faces | 0.034 | 5.3 — McAdams hot-up at L_c 74 mm | 0.18 |
| Deck radiation | 0.0894 env. | 8.38 h_r° × ε_app 0.93 × F 0.55, mixed surroundings above (open sky, not a facing plate — the two-surface 0.755 applies only against steel) | 0.38 |
| Wall fields E+S+W | — | 5.7-class vertical channels at L 40, no floor-plume preheat (the deck exhausts upward, away from the walls) | 0.56 |
| Bare walls + flange | 0.140 | 4.8 Churchill–Chu + radiation at F 0.65 sun-soaked surroundings | 1.33 |
| Ears | 0.031 | thin horizontal flanges, carried from the ledger of record | 0.15 |
| Lid, facing down | 0.102 | 2.6 McAdams hot-down + 3.1 radiation (8.38 h_r° × ε_eff 0.735 × F 0.5 to frame steel) | 0.58 |
| **Total** | | | **6.21 → R_ext = 0.161 °C/W** |

**R_ext = 0.161 °C/W mid [0.12 … 0.20]** (optimistic edge: top of the h_eff band, no preheat; conservative: bottom of the band, radiation floors). Two structural wins over the attitude of record, both free: the primary 0.762 m² field finally gets a competent coefficient (4.9 against 2.58 fins-down — the ledger row nearly doubles even after the spreading debit), and the sunlit-shield collapse disappears because the lid faces down where no shield is needed — the 0.12 W/K shielded-lid row becomes an honest 0.58.

### Verdict against the budgets

Sink base = 48 + 100 × 0.161 = 64.1 °C; passive internal air = 64.1 + 9 = **73.1 °C against the 75 °C gate — the closest any free-convection attitude comes to passive: 1.9 K clear at mid, but the mid R_ext of 0.161 sits marginally over the 0.16 passive budget**, so the pass consumes the budget's reserve and the attitude is carried as budget-marginal, not passing; Orin TTP 73.1 against 80 — 6.9 K. Against the recorded menu — fins-down deck gap 0.25, fins-down free air 0.23, on-side 0.22, ear-conduction 0.13 effective — fins-up at 0.161 slots between the conduction mount and everything else, and it is the only entry that gets near the budget on air alone. Stacking the ear lever on top is straightforwardly additive: with G_cond = 10 W/K to a member at 56 °C, base = (100 + 6.21 × 48 + 10 × 56)/16.21 = 59.1 °C — R_eff 0.11, air margin 6.9 K.

Three conditions bound the paper pass, none waivable:

- **The band spans the gate and the mid sits at the budget's edge.** At the conservative edge (0.20) the air computes 77.0 °C and busts by 2.0 K; the bound internal chain (+13 K) busts even at mid. The h_eff 4.9 is DERIVED — the attitude must soak in attitude before any passive claim.
- **Fins-up is a new orientation case the records of record do not yet carry.** A fins-up passive claim contradicts thermal_orientation_v1's binding headline (no free-convection orientation goes passive) and its note-3 forbidden-attitude list, so adopting the attitude is a records change, named here as an enclosure-loop finding: a new case (e) in the orientation §5 decision table, the drawing MOUNTING notes 3–5, and thermal_v1's free-convection sentence. Until those land, the fan posture of record holds: P11 fitted in every free-convection install; fan omission is authorized only by the case-(d) conduction gate (G_cond ≥ 10 W/K verified) — a fins-up fan-off excursion retires the h_eff band but does not by itself authorize omitting the fan on a free-convection mount.
- **The deck now points at the sun.** An unshaded fins-up deck absorbs α_s 0.25 × ≈ 900 W/m² × 0.0894 m² ≈ **20 W of solar gain — a fifth of the box's own heat**, worth +20 × 0.161 ≈ +3.2 K on the base — more than the 1.9 K mid margin: unshaded fins-up fails at mid. The mount carries an open-sided shade at plume-escape standoff (≥ 100 mm class, sides open — a 10 mm gap is sub-critical Rayleigh and conducts to the shield), or the +3 K residue is re-verified in this attitude with the deck to the sky. The residue of record was verified shield-over-lid, horizontal; it does not transfer.
- **The mount detail is the open item.** The ears land at the top plane, so the base frame rises to them; whatever form it takes, it must not shade the deck channels, must keep the lid gap below open, and must hold the install rule — ≥ 40 mm free air beyond the fin tips and ≥ 100 mm clear at both channel end faces. The hatch and lid face the frame: service access in this attitude is from below, priced into the mount design, and the Gore vent and connector drip attitudes are re-checked against the inversion before the drawing's permitted-attitude note extends to fins-up.

# The comparison metric and the commercial field

The metric that makes fanless boxes comparable is the area loading — the average coefficient the whole exterior must deliver for the box to shed its heat at its rated corner:

$M = Q/(A_{wetted} \times \Delta T_{allow})\ \ [W/m^2K]$

Free air sets a physical ceiling on what M can honestly be, and the ceiling is geometry-dependent, because the two supplies scale differently: convection on the wetted area runs from ~1.5 W/m²K in deep choked channels to ~6 on open plates, while radiation leaves only from the projected envelope and so adds h_r° ε × (A_env/A_wetted) on the wetted basis — 7.54 × the augmentation ratio's inverse at ε 0.9. A deep fin deck (augmentation 8+) therefore tops out near ~6 W/m²K, a shallow-ribbed box near ~10, a bare box at ~11–12: **a product's M is judged against its own still-air ceiling, computed from its own envelope-to-wetted ratio, never against a single number. A product scoring above its own ceiling is not doing what its rating sheet implies in still air** — it is banking on chassis conduction into the mount, duty-cycle throttling, or a rating taken at a kinder corner. The secondary figure W/L (dissipation per litre of envelope) is the density number vendors quote. Conventions: commercial boxes get an 85 °C internal-electronics-class gate (none publish an internal air limit) minus rated ambient; this box uses its own binding gate, 75 − 45 = 30 K; Q is dissipated heat, not PSU rating; commercial fin geometry is scaled from datasheet drawings at ±30 % (full estimate ledger in the internal `product_metric_study`; the scored inputs ship here as [`products.csv`](products.csv)).

| # | Product | Module / config | Q (W) | ΔT (K) | A_wetted (m²) | M (W/m²K) | W/L |
|---|---|---|---|---|---|---|---|
| 1 | Syslogic RPC RML A4AGX | Jetson AGX Orin 64GB | 60 | 15 | 0.27 EST | **14.8** (7.4 at 30 W sustained) | 14.1 |
| 2 | Advantech UNO-2484G | Core i7-U 15 W | 30 | 25 | 0.10 EST | **12.0** | 26.8 |
| 3 | OnLogic Karbon 801 | 12th-gen Core, 35 W fanless | 45 EST | 15 | 0.28 EST | **10.7** | 14.1 |
| 4 | Cincoze DS-1300 | Xeon/Core, 35 W config | 45 EST | 15 | 0.33 EST | **9.1** | 8.6 |
| 5 | Moxa V2406C | Core i7-U 15 W | 25 EST | 15 | 0.19 EST | **8.8** | 8.9 |
| 6 | OnLogic Karbon 804 | 12th-gen Core, 35 W fanless | 50 EST | 15 | 0.40 EST | **8.3** | 5.5 |
| 7 | Neousys NRU-220S | AGX Orin, 30 W passive mode | 40 EST | 15 | 0.35 EST | **7.6** | 15.2 |
| 8 | Vecow EAC-5000 | AGX Orin, 30 W fanless | 40 EST | 15 | 0.35 EST | **7.6** | 6.4 |
| 9 | Neousys SEMIL-1700 | Xeon E, IP67 | 50 EST | 15 | 0.45 EST | **7.4** | 8.1 |
| 10 | **This box** | AGX Orin, 100 W internal | 100 | 30 | 1.16 (EST walls; fin deck alone 0.762 published) | **2.9** (4.4 fin-deck-only) | 7.2 |

**This box ranks last of ten — the lightest area loading in the field by ~2.5×, and the design with by far the widest margin below its own still-air ceiling.** $M = 100/(1.16 \times 30) = 2.9\ W/m^2K$ asked of every wetted square metre, 4.4 even charging all 100 W to the fin deck alone — against a fins-up supply of G/A = 6.21/1.16 ≈ 5.4 W/m²K, which is the whole reason fins-up gets within reach of passive here and nowhere else in the table. The field reads cleanly once each M is set against its own ceiling: the Syslogic headline at 14.8 sits ~50 % above even its own ~10 W/m²K shallow-fin ceiling — the one unambiguous over-claim, bought with mount conduction, throttling, or an ambient-power pair the datasheet never delivers simultaneously (at a self-consistent 30 W sustained it lands at 7.4, comfortably under). The UNO-2484G (12.0 against a ~13 thin-slab ceiling — its bare envelope is nearly all of its wetted area, so radiation supplies almost the full 7.54 × 0.9) and the Karbon 801 (10.7, right at its ~10.7 ceiling) are at-the-limit designs, honest only if everything works at once; the rest of the field (Cincoze, Moxa, Karbon 804, NRU-220S, EAC-5000, SEMIL-1700) sits below its own ceiling — the Jetson-native and IP67 designs cap Q to what their decks can shed. The lesson is not that this box needs more area — it already carries more wetted area per watt than anything surveyed, and fin height saturates (h, not area, is the bottleneck) — but that it carries 2–3× the heat at a 10 K stricter gate, and the commercial field's implicit answer to that arithmetic is chassis conduction: exactly the ≥ 10 W/K ear lever, the one configuration of record that passes outright.

# Test correlation — the sealed soak

The model above is a claim; the 2 h sealed soak is the verdict. Setup of record (thermal_v1 §6): **128 W electrical (≈ 100 W internal), +45 °C ambient equivalent, P11 fan running** — the passive claim is not carried into the chamber — with the B21 fan step-up pre-staged. Three protocol conditions are binding, each bought by a specific model correction:

- **The sun shield is heated to its sunlit temperature (≈ ambient +20 K), not left at chamber temperature** — a cold shield reopens the lid path the corrected ledger closed, and the soak would pass a case the field fails. A fins-up soak carries the mirror condition: the deck-side solar load is applied (heated shade or equivalent flux) or the attitude's residue is measured, not assumed.
- **One thermocouple on the machine member or spreader pad at an ear, one on the ear beside it** — the pair that measures G_cond and can re-open the passive verdict: ≥ 10 W/K with the member ≤ ambient +10 K is the case that flips the box fanless.
- **A 30 min fan-off excursion at the end of soak** — the measurement that turns the model into data. It yields the true passive exterior resistance directly, $R_{ext} = (T_{base} - T_{amb,eq})/Q$, and one ledger inversion retires the DERIVED channel band: $h_{eff} = (Q/\Delta T_{base} - G_{other})/(A_{deck}\,\eta\,f_{pre}\,f_{spread})$ — fins-up, a base settling 16.1 K over the equivalent gives (100/16.1 − 3.18)/0.618 = 4.9 W/m²K, confirming the mid; anything under ~3.4 moves the attitude out of the passive conversation. On conduction mounts the same excursion is the gate for the fan-omitted posture. A fins-up install additionally maps internal stratification against the TMP1075 (the hot pocket moves with attitude; +1–2 K sensor bias expected) before the 75 °C gate is trusted.

Pass gates, all simultaneous, zero throttle:

| Gate | Limit |
|---|---|
| TMP1075 internal air | ≤ 75 °C |
| Throttling | zero — Orin TTP behaviour observed against the 80 °C TDG-10943-001 limit |
| Can shell | ≤ 85 °C |
| Radio surface | ≤ 85 °C |
| DCM lead copper | ≤ 105 °C |

A miss applies the pre-approved levers in priority order: verified ear conduction first (the only verdict-flipping lever), then orientation within the permitted attitudes, then JCB002 standoffs and the B21 fan step-up, then north-wall field re-litigation.

# Sources

Every correlation, coefficient and factor above traces here.

- **Books and papers:** [Bergman, Lavine, Incropera, DeWitt — Fundamentals of Heat and Mass Transfer, 8th ed., Wiley](https://www.wiley.com/en-us/Fundamentals+of+Heat+and+Mass+Transfer,+8th+Edition-p-9781119353881) (Ch. 9 free convection: Churchill–Chu Eqs. 9.26–9.27, McAdams Eqs. 9.30–9.32, MacGregor–Emery Eq. 9.53; Ch. 3 fins; Ch. 13 radiation); [Kraus & Bar-Cohen — Design and Analysis of Heat Sinks, Wiley](https://www.wiley.com/en-us/Design+and+Analysis+of+Heat+Sinks-p-9780471017554) (fin efficiency, array optimization, least-material m·b ≈ 1.4192); [Elenbaas 1942 — Heat dissipation of parallel plates by free convection, Physica 9(1)](https://doi.org/10.1016/S0031-8914(42)90053-3) ([record](https://www.sciencedirect.com/science/article/abs/pii/S0031891442900533)); [Bar-Cohen & Rohsenow 1984 — Thermally Optimum Spacing of Vertical, Natural Convection Cooled, Parallel Plates, J. Heat Transfer 106(1)](https://doi.org/10.1115/1.3246622) ([record](https://asmedigitalcollection.asme.org/heattransfer/article/106/1/116/414436/Thermally-Optimum-Spacing-of-Vertical-Natural)); [Rohsenow, Hartnett, Cho — Handbook of Heat Transfer, 3rd ed., McGraw-Hill](https://www.mheducation.com/highered/mhp/product/handbook-heat-transfer.html) ([full text](https://www.accessengineeringlibrary.com/content/book/9780070535558)) (Raithby–Hollands Ch. 4, air property tables).
- **App notes and articles:** [TI AN-2020 — Thermal Design By Insight, Not Hindsight (SNVA419C)](https://www.ti.com/lit/an/snva419c/snva419c.pdf); [ADI MT-093 — Thermal Design Basics](https://www.analog.com/media/en/training-seminars/tutorials/mt-093.pdf); [HeatSinkCalculator — Sizing heat sinks using a few simple equations](https://www.heatsinkcalculator.com/blog/sizing-heat-sinks-with-a-few-simple-equations/); [Simons 2001 — Simplified Formula for Estimating Natural Convection Heat Transfer Coefficient on a Flat Plate, Electronics Cooling](https://www.electronics-cooling.com/2001/08/simplified-formula-for-estimating-natural-convection-heat-transfer-coefficient-on-a-flat-plate/); [Simons 2002 — Estimating Natural Convection Heat Transfer for Arrays of Vertical Parallel Flat Plates, Electronics Cooling](https://www.electronics-cooling.com/2002/02/estimating-natural-convection-heat-transfer-for-arrays-of-vertical-parallel-flat-plates/); [Electronics Cooling 2024 — A Simple Method for Estimating Radiation Heat Transfer](https://www.electronics-cooling.com/2024/02/calculation-corner-a-simple-method-for-estimating-radiation-heat-transfer/); [Qpedia/ATS — How Heat Sink Fin Spacing Plays a Key Role in Natural Convection Cooling](https://www.qats.com/cms/2010/09/08/how-heat-sink-fin-spacing-plays-a-key-role-in-natural-convection-cooling-and-how-you-can-optimize-it/).
- **Videos:** [Altium Academy — Thermal Management: Sizing a Component Heatsink](https://www.youtube.com/watch?v=-GWCnSB8s8o); [ATS — QPEDIA Explains: Optimal Heat Sink Design](https://www.youtube.com/watch?v=HMKhrfnhmxo); [NPTEL (Prof. Shankar Krishnan, IIT Bombay) — Heat Sink Design](https://www.youtube.com/watch?v=uPzIOt1kaXM).
- **Project records (internal, not included in this repository):** `integration/thermal_v1.md` (binding verdict, corrected ledger, soak gates); `integration/thermal_model_v1.md` (fin trade space, sweep); `integration/thermal_redteam_v1.md` (corrected exterior ledger, gate corrections); `integration/thermal_orientation_v1.md` (per-orientation R_ext, ear-conduction case, drawing rule); `thermal/product_metric_study.md` (scored survey, estimate ledger — the studied products ship here as [`products.csv`](products.csv)); `thermal/research_sources.md` (verified source library).
