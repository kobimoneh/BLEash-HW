# BLEash Hardware – Change History

## 2026-12-13 (late night) - cat Buzzer: second LED, eyes and nose
- Buzzer_1 schematic: added second bicolor LED D4 (same part as D3, LSG T676) with R10/R11 1k. Nets LED2_G = U1 pin 15 (P2.04), LED2_R = U1 pin 16 (P2.05), LED2_AG/LED2_AR between resistors and LED. Original Buzzer schematic unchanged. Schematic DRC 0 errors.
- Buzzer_PCB_1 placement (EasyEDA coords, mm; ears are at -Y so the face reads upright when the board is turned 180 deg):
  - Eyes: D3 (15, 1) with R6 (17.3, 1) / R7 (18.3, 1); D4 (-15, 1) with R10 (-17.3, 1) / R11 (-18.3, 1).
  - Nose: SW1 (0, 8), rotation 90.
  - BZ1 moved from (0, 6.73) to (0, 17.7) (chin), R5 to (7.5, 17.7).
- Outline replaced by an original cat head (round head + two pointed ears, bow removed; it also sat next to the antenna): about 52.4 x 57.2 mm. Holes unchanged at (+-18, 11), (+-18.5, -21).
- PCB DRC: 177 connection errors only (unrouted), no clearance/outline errors.
- Backup: backup/BLEash_2026-12-13_cat_eyes.epro2. Firmware needs a board variant for LED2 on P2.04/P2.05.

## 2026-12-13 (night) - cat-head Buzzer variant
- New board buzzer_1 (schematic Buzzer_1, PCB Buzzer_PCB_1) = copy of buzzer (copy/paste in project tree). Original buzzer / Buzzer_PCB untouched.
- Buzzer_PCB_1 outline replaced by a cat head with ears and bow, imported from buzzer_cat_outline.dxf (generator buzzer_cat_outline.py). About 52.4 x 59.3 mm (was 30 x 50 R5). Ears + bow are at the antenna end (-Y), so AE1 stays at the board edge.
- Component placement kept exactly as on Buzzer_PCB; all parts are inside the new outline (BT1 GND pad 1.3 mm from top edge, AE1 about 2 mm from edge).
- Mounting holes H1..H4 (with their keepout regions) moved to (-18,11), (18,11), (-18.5,-21), (18.5,-21) mm.
- Old dimensions removed. DRC: 167 connection errors only (unrouted), no clearance/outline errors.
- Backup: backup/BLEash_2026-12-13_kitty.epro2. The existing Buzzer enclosure (30 x 50 board) does not fit this board.

## 2026-12-13 (evening)
- **Tag_PCB:** Removed the Top and Bottom GND pours (POUR2, POUR3), per Kobi. Tracks started inside them took the GND net instead of the pad's net. Inner1 GND copper and the net classes are unchanged. Top/Bottom pours go back in after routing.
- **Tag_PCB:** Kobi started hand routing (placement adjusted). About 21 short segments drawn while the pour was there carry net GND at 7 mil and should be redrawn.
- **EasyEDA settings (this PC):** PCB/Footprint > General > "Move the footprint, wire's following way" changed from "Wire not following" to **"Wire following"**, so tracks follow a moved part (Ctrl+Alt at drag start to detach). Noted, not changed: "Start Track Width for New Document" is a custom 7 mil (set "Follow Rule" to use the net-class widths). Vias while routing: double-click (setting already on).
- **Backup:** Local copy `HW\backup\BLEash_2026-12-13_evening.epro2`.

## 2026-12-13
- **Buzzer:** Added accelerometer **U2 ST LIS2DW12TR** (LGA-12 2x2 mm, LCSC C189624, per Kobi) on I2C: SCL = **P1.11** (U1 pin 39, nRF54L15 dedicated TWIM clock pin), SDA = **P1.12** (pin 40), INT1 = **P1.13** (pin 41, net ACC_INT1). CS tied to VDD (I2C mode), SDO/SA0 to GND (7-bit address **0x18**), RES and both GND pins to GND, VDD and VDD_IO to VDD, INT2 and NC no-connect. Pull-ups R8/R9 4.7 kΩ 0603 (UNI-ROYAL 0603WAF4701T5E, C23162) to VDD; decoupling C2 100 nF (Yageo CC0603KRX7R9BB104, C14663) and C3 10 µF (Samsung CL10A106KP8NNNC, C19702), all JLC basic parts.
- **Buzzer:** Test pad TP1 (net GPIO1) moved from P1.11 to **P1.06** (U1 pin 7) to free P1.11 for I2C SCL. Schematic DRC: 0 errors (3 old warnings: DECA wire name, Y102/J2 supplier attributes, unused U1 pins). Pushed to Buzzer_PCB; U2, R8, R9, C2, C3 are not placed yet (outside the board).
- **Tag_PCB:** Prepared for routing (not routed). Net classes: **POWER** = VDD, VBAT, GND, DCC, DECA, DECD at **0.4 mm** (min 0.254); **RF** = ANT, ANT_FEED, RF, RF1, RF2 at **0.36 mm** (50 Ω microstrip on L1 over the L2 plane, 0.2104 mm 7628 prepreg, Er 4.4; min 0.3, max 0.4); all other nets default **0.254 mm (10 mil)**.
- **Tag_PCB:** GND copper regions on Top, Inner1 and Bottom covering the whole board (clipped by the Ø40 outline, hole keepouts and the antenna keepout). Inner1 is a GND copper region with Keep Island = Yes, so it fills before any GND vias exist; Inner1 stays a Signal layer because footprint objects sit on it (switching to PlaneZone needs that layer empty). Top/Bottom pours use Keep Island = No. PCB DRC: 96 errors, all "connection" (unrouted). Not autorouted.
- **Backup:** Local copy `HW\backup\BLEash_2026-12-13_accel_tagprep.epro2`.

## 2026-12-13 (earlier)
- **Tag:** BT1 changed from SMTU2032-C (CR2032) to Renata **SMTU2450N-LF** (CR2450, LCSC C5443913), so both boards use CR2450. Pushed to Tag_PCB (device change only, no net changes).
- **Tag:** The CR2450 holder did not fit the Ø34 mm board, so the outline grew to **Ø40 mm** (per Kobi). BT1 centred at (0, 0) on the bottom.
- **Tag:** Mounting holes H1–H4 moved to a 23 × 23 mm square at (±11.5, ±11.5) mm (round-number spacing, per Kobi), keepouts moved with them. PCB DRC: only unrouted connection errors.
- **Buzzer and Tag:** Stackup set to 4-layer **1.0 mm** (core 0.4788 mm, other layers as the JLC 7628 stackup).
- **Backup:** Local copy `HW\backup\ProPrj_BLEash_2026-12-13.epro2`.

## 2026-12-12
- **Buzzer:** BUZZ_B moved from P2.01 (U1 pin 12) to **P1.03** (pin 4), because nRF54L15 PWM only reaches port P1 and the buzzer is driven differentially (two pins kept, per Kobi). Schematic DRC: 0 errors. Pushed to Buzzer_PCB (U1:4 = BUZZ_B, U1:12 unconnected).
- **Docs:** Corrected the test pad ports (the old P2.00–P2.02 text was wrong) and added the crystal part numbers and load capacitance.
- **Cable:** Checked J1 (503480-0800, dual top/bottom contact) on all three boards. Programmer: 1 GND, 2 UART_TX, 3 UART_RX, 4 GND, 5 RESET_N, 6 SWDCLK, 7 SWDIO, 8 VDD. Buzzer and Tag: 1 VDD, 2 SWDIO, 3 SWDCLK, 4 RESET_N, 5 GND, 6 UART_RX, 7 UART_TX, 8 GND. Mapping is n to 9-n, so the cable is an untwisted same-side (Type A) 8-way 0.5 mm FFC.
- **Programmer J3:** Confirmed it already matches the Nucleo MIPI10 debug connector (10-pin 1.27 mm SMT, same pinout). No change.
- **Programmer:** Routed Programmer_PCB (4 layers).
  - Rules: signals 10 mil, power nets (VBUS, 5V, 3V3, FT_3V3, PWR_SW, GND) 0.4 mm, differential pairs USB_DP/DM and FT_DP/DM at 0.27 mm / 0.127 mm gap.
  - Inner1 is a solid GND plane (PlaneZone). Routing on Top, Inner2 and Bottom.
  - Autorouter reached 95.8% with 27 vias, then USB_DP (J2 A6 to D1) was finished with 2 more vias. 100% routed, 29 vias.
  - DRC: 3 open items. USB_DP vs USB_DM length mismatch 127.5 mil (about 20 ps, harmless at USB full speed). J2 USB-C footprint GND pads sit 5.7 mil from the shell slots (inside the footprint, typical for this part).
  - Cloud backup "main_2026-12-12_programmer_routed".
- **Backup:** Created cloud backup "main_2026-12-12_after_rename" in EasyEDA (File > Project Backup). Saved a local copy to `HW\backup\ProPrj_BLEash_2026-12-12.epro2` (1.7 MB).
- **All boards:** Renamed in EasyEDA. Schematic1/PCB1 → **Buzzer / Buzzer_PCB**, Schematic2/PCB2 → **Tag / Tag_PCB**, Schematic3/PCB3 → **Programmer / Programmer_PCB**. Documents updated to the new names.
- **Programmer:** R5 (power LED resistor) changed from 4.7 kΩ to **5.1 kΩ**, using the same part as R1 (UNI-ROYAL 0603WAF5101T5E, LCSC C23186). Pushed to Programmer_PCB.
- **Programmer:** Programmer_PCB physical stackup set to the real JLCPCB **JLC04161H-7628** values. EasyEDA's default entry had a 1.51 mm core under the top layer. Corrected values: L1 1 oz / PP 7628 0.2104 mm Er 4.4 / L2 0.5 oz / core 1.065 mm Er 4.43 / L3 0.5 oz / PP 7628 0.2104 mm / L4 1 oz.
- **Programmer:** Impedance table created ([programmer_impedance.md](programmer_impedance.md)). USB D+/D- 90 Ω diff = 10.6 mil / 5 mil gap. 50 Ω SE = 14.2 mil.

## 2026-12-11
- **Review:** Full design review of all three boards (schematics complete, PCBs placed but unrouted). Findings are listed in README §3.
- **Buzzer and Tag:** Kobi moved components on both PCBs. Netlist check showed no net changes (Channel ID updates only).
- **Buzzer:** Added test pads TP1–TP5 (TESTPAD_SMD_D1.5) on P2.00 (U1 pin 11), P2.01 (pin 12), P2.02 (pin 13), GND and VDD. Pushed to Buzzer_PCB. Pads are not yet placed inside the board outline.
- **Tag:** Kobi added the test points in the schematic. Tag_PCB update and placement are still pending.
- **Programmer:** R5 changed from 1 kΩ to **4.7 kΩ** (later changed to 5.1 kΩ, see 2026-12-12).
- **Programmer:** All 0402 passives changed to **0603** and pushed to Programmer_PCB. Footprint swaps only, no net changes:
  | Ref | Value | New part | LCSC |
  |---|---|---|---|
  | C1 | 10 nF | FH 0603B103K500NT | C57112 |
  | C3, C4, C5 | 100 nF | Yageo CC0603KRX7R9BB104 | C14663 |
  | C6, C7 | 47 pF | Samsung CL10C470JB8NNNC | C1671 |
  | C8, C9 | 1 µF | Samsung CL10A105KB8NNNC | C15849 |
  | R1, R2 | 5.1 kΩ | UNI-ROYAL 0603WAF5101T5E | C23186 |
  | R3, R4 | 27 Ω | UNI-ROYAL 0603WAF270JT5E | C25190 |
  | R5 | 4.7 kΩ → 5.1 kΩ | UNI-ROYAL 0603WAF5101T5E | C23186 |
  | R6, R7 | 1 kΩ | UNI-ROYAL 0603WAF1001T5E | C21190 |

## 2026-12-10
- Project created in EasyEDA Pro (schematic dates from the title block).
