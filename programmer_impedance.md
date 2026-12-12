# BLEash Programmer (Programmer_PCB) – Stackup & Impedance Table

Fab stackup: **JLCPCB JLC04161H-7628**, 4 layers, 1.6 mm finished.
Widths and gaps are in **mil** (1 mil = 0.0254 mm).

## Stackup

| Layer | Material | Thickness (mil) | Thickness (mm) | Er |
|---|---|---|---|---|
| Top solder mask | LPI | 0.4 | 0.01 | 3.3 |
| L1 Top | Cu 1 oz | 1.38 | 0.035 | – |
| Prepreg | PP 7628 (49% RC) | 8.28 | 0.2104 | 4.4 |
| L2 Inner1 (GND plane) | Cu 0.5 oz | 0.6 | 0.0152 | – |
| Core | FR4 | 41.93 | 1.065 | 4.43 |
| L3 Inner2 | Cu 0.5 oz | 0.6 | 0.0152 | – |
| Prepreg | PP 7628 (49% RC) | 8.28 | 0.2104 | 4.4 |
| L4 Bottom | Cu 1 oz | 1.38 | 0.035 | – |
| Bottom solder mask | LPI | 0.4 | 0.01 | 3.3 |

Total ≈ 63.3 mil (1.61 mm).

## Impedance table

Outer-layer microstrip. L1 references L2, L4 references L3.

| Net | Target | Layer | Width (mil) | Gap (mil) | Calculated |
|---|---|---|---|---|---|
| USB D+/D- (J2 to U1 FT231XS) | 90 Ω diff ±10% | L1 or L4 | 10.6 | 5.0 | 89.9 Ω |
| USB D+/D- (alt, wider gap) | 90 Ω diff ±10% | L1 or L4 | 11.4 | 5.9 | ~90 Ω |
| 50 Ω single-ended (reference) | 50 Ω ±10% | L1 or L4 | 14.2 | – | 50.7 Ω |
| UART, SWD, FFC signals | not controlled | any | 8 | – | – |
| Power (VBUS, 3V3, target VDD) | not controlled | any | ≥ 16 | – | – |

## Notes

- Values come from a 2D quasi-static field solve that includes the solder mask, and they agree with Hammerstad–Jensen to within 0.5 Ω. Before ordering, confirm them in the JLCPCB impedance calculator: https://jlcpcb.com/pcb-impedance-calculator
- L2 must be a solid GND plane under the USB pair, with no splits or slots. If you route on the bottom, L3 must be solid as well.
- The FT231X is USB full-speed (12 Mbit/s). With short traces, the 90 Ω target is good practice rather than critical.
- Stackup source: JLC04161H-7628 data (prepreg 7628 Er 4.4, core Er 4.43).
