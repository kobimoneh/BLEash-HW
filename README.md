# BLEash – Hardware

BLEash is a set of Bluetooth LE devices built on the Nordic nRF54L15, designed in EasyEDA Pro (project "BLEash"). The design has three boards:

| Board | EasyEDA (schematic / PCB) | Purpose |
|---|---|---|
| **Buzzer** | Buzzer / Buzzer_PCB | Coin-cell BLE unit with buzzer, vibration motor, LED and button |
| **Tag** | Tag / Tag_PCB | Small round coin-cell BLE tag with LED |
| **Programmer** | Programmer / Programmer_PCB | USB-C programming and debug adapter for Buzzer and Tag |

> The requirements below come from the current design. Items marked **TBD** have not been specified yet.

## 1. System requirements

| ID | Requirement | Status |
|---|---|---|
| SYS-1 | Buzzer and Tag communicate over Bluetooth LE (2.4 GHz). | Design |
| SYS-2 | Buzzer and Tag run from one CR2450 coin cell (3 V nominal). | Design |
| SYS-3 | The buzzer gives audible (buzzer) and haptic (vibration motor) alerts. | Design |
| SYS-4 | Both devices show status with an LED (bicolor on the Buzzer). | Design |
| SYS-5 | Both devices can be programmed and debugged over SWD through an 8-pin 0.5 mm FFC from the Programmer. | Design |
| SYS-6 | The Programmer gives USB-to-UART (FT231XS) access to the target. | Design |
| SYS-7 | The target is powered from the coin cell or from the Programmer, and the Programmer can never charge the cell (D1 blocking diode). | Design |
| SYS-8 | Test pads for 3 GPIOs, GND and VDD on Buzzer and Tag (Buzzer P1.06/P1.10/P1.09, Tag P0.01/P0.00/P2.10) | Design |
| SYS-9 | Battery life target | **TBD** |
| SYS-10 | RF range / TX power target | **TBD** |
| SYS-11 | 3D printed enclosure; battery held in its holder by the bottom half of the enclosure. PCBs 1.0 mm thick. | Design |
| SYS-12 | Certification (CE / FCC) | **TBD** |

## 2. Specifications

### 2.1 Buzzer (Buzzer_PCB)
- MCU: Nordic **nRF54L15-QFAA** (QFN48), with Epson FC-12M 32.768 kHz X1A0000610008 (Y101, CL 9 pF, LCSC C96341) and Epson FA-128 32 MHz Q22FA12800025 (Y102, CL 8 pF, LCSC C187794). No external load caps; the internal caps are set in firmware. Same crystals on the Tag.
- Power: CR2450, VBAT → D1 PMEG2010EAZ → VDD.
- Antenna: Pulse **W3008C** chip antenna with a pi matching network. The network must be tuned with a VNA.
- Buzzer: BZ1, 4 kHz passive transducer, driven differentially from BUZZ_A (P1.02) and BUZZ_B (P1.03, both PWM-capable port P1) through 100 Ω, with a 100 kΩ bleed resistor (R5).
- Vibration motor: low-side switched by **AO3400A**, with a flyback diode.
- Bicolor LED, push button.
- Debug: 8-pin 0.5 mm FFC (SWD, UART, VDD, GND).
- Accelerometer: ST **LIS2DW12TR** (U2) on I2C, SCL P1.11, SDA P1.12, INT1 P1.13 (ACC_INT1), address 0x18 (SA0 = GND), 4.7 kΩ pull-ups R8/R9, C2 100 nF + C3 10 µF.
- Test pads TP1–TP3 = GPIO1–3 on P1.06, P1.10, P1.09, plus GND, VDD, and TP6–TP9 on SWDIO, SWDCLK, UART_RX, UART_TX (1.5 mm round SMD pads).

### 2.2 Tag (Tag_PCB)
- Round board, **Ø40 mm**, 1.0 mm thick, outline centred at (0, 0). nRF54L15-QFAA, W3008C antenna, LED and FFC debug connector.
- Battery: CR2450 in a Renata **SMTU2450N-LF** holder (BT1, LCSC C5443913) on the bottom side, centred at (0, 0), pads at Y ±16.9 mm. Pad 1 = VBAT, pad 2 = GND.
- Mounting holes H1–H4: Ø2.2 mm unplated, on a 23 × 23 mm square at (±11.5, ±11.5) mm, each with a 2.489 mm radius keepout.
- Test pads TP1–TP3 = GPIO1–3 on P0.01, P0.00, P2.10, plus GND and VDD (from the netlist; not re-checked in the schematic).

### 2.3 Programmer (Programmer_PCB)
- USB-C receptacle (USB4105-GF-A) with 5.1 kΩ CC pull-downs (R1, R2) and USBLC6-2SC6 ESD protection.
- USB-UART: **FT231XS-R** (USB full-speed, 12 Mbit/s), with 27 Ω series resistors and 47 pF caps on D+/D-.
- 3.3 V LDO: **TLV75533PDBVR**.
- Debug: 10-pin 1.27 mm Cortex SWD header (FTSH-105-01-L-DV-K) and 8-pin 0.5 mm FFC 503480-0800 to the target.
- Target power switch S1, power LED D3 (R5 5.1 kΩ), status LED D4.
- All passives are 0603 (JLCPCB basic parts where available).
- Stackup and impedance: see [programmer_impedance.md](programmer_impedance.md). 4-layer JLC04161H-7628, 1.6 mm. USB pair is 90 Ω differential: 10.6 mil width, 5 mil gap on L1 over the L2 GND plane.
- Routing (2026-12-12): 100% routed, 29 vias. Inner1 (L2) is a solid GND plane; signals on Top, Inner2 and Bottom. USB_DP uses 2 vias near J2, so part of the pair is not on L1.

### 2.4 Fabrication
- Fab and assembly: JLCPCB.
- Programmer: 4-layer, 1.6 mm, JLC04161H-7628.
- Buzzer and Tag: 4-layer, **1.0 mm**. L1 1 oz / PP 7628 0.2104 mm Er 4.4 / L2 0.5 oz / core 0.4788 mm Er 4.43 / L3 0.5 oz / PP 7628 0.2104 mm / L4 1 oz.

## 3. Open design items (from the 2026-12-11 review)
1. C113 (3.9 pF) is connected to NRESET_IC. Nordic's reference places it on DECA/DECRF.
2. Motor inrush on the CR2450 risks MCU brownout. A larger reservoir or soft-start is needed.
3. The RF matching network sits outside the ground pour on Buzzer_PCB and Tag_PCB.
4. Mounting holes and the coin-cell holder are close to the antennas, which will detune them.
5. Programmer FT231X VCCIO is tied to target VDD. Feed it from 3V3 or add series resistors.
6. Verify the matching network values against Nordic's QFAA reference BOM.
7. Confirm whether BZ1 is piezo or magnetic. A magnetic part needs a transistor driver.
8. ~~Confirm the FFC cable type.~~ Checked 2026-12-12: J1 is reversed on purpose (Programmer pin n = target pin 9-n). Use an untwisted 8-way 0.5 mm FFC with same-side contacts (Type A), both boards component side up. An opposite-side (Type B) or twisted cable shorts VDD to GND.
9. ~~Re-run placement on the Programmer after the 0402 → 0603 change.~~ Done; board routed 2026-12-12. Open DRC items: USB pair length mismatch 127.5 mil (harmless at full speed) and J2 footprint GND pad to shell slot 5.7 mil.
10. Place test pads TP1–TP5 on the Buzzer and Tag PCB layouts.

See [HISTORY.md](HISTORY.md) for the change log.
