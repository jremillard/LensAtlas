# Infrared-cut coating, 27 layers

<!-- Written by tools/coating_format.py from coating.json. Change that file, not this one. -->

- coating: US6538824B1/ir-cut-27-layers
- source: US6538824B1, table of the 27-layer near-infrared cut coating
- type: infrared-cut-filter
- layers: 27
- light comes from: air
- substrate: N-BK7
- response: 400 to 1000 nm in steps of 5 nm, 0 to 60 degrees in steps of 10, both sides
- confidence: high
- read by: AI

Data: [coating.json](coating.json), [response.csv](response.csv)

## Description

Lets visible light through and reflects the near infrared, to which camera sensors respond. It sits on the
plate in front of the sensor. The same coating is printed in many Olympus zoom lens patents.

## Layers

From the side the light comes from to the substrate.

| layer | substance | material or index | thickness (nm) | printed in the source |
|---|---|---|---|---|
| 1 | SiO2 | SiO2-1.454-at-780 | 87.19 | layer 27: 87.19 nm, 0.65 |
| 2 | TiO2 | TiO2-2.316-at-780 | 99.34 | layer 26: 99.34 nm, 1.18 |
| 3 | SiO2 | SiO2-1.454-at-780 | 160.97 | layer 25: 160.97 nm, 1.20 |
| 4 | TiO2 | TiO2-2.316-at-780 | 95.13 | layer 24: 95.13 nm, 1.13 |
| 5 | SiO2 | SiO2-1.454-at-780 | 154.26 | layer 23: 154.26 nm, 1.15 |
| 6 | TiO2 | TiO2-2.316-at-780 | 84.19 | layer 22: 84.19 nm, 1.00 |
| 7 | SiO2 | SiO2-1.454-at-780 | 160.97 | layer 21: 160.97 nm, 1.20 |
| 8 | TiO2 | TiO2-2.316-at-780 | 84.19 | layer 20: 84.19 nm, 1.00 |
| 9 | SiO2 | SiO2-1.454-at-780 | 147.55 | layer 19: 147.55 nm, 1.05 |
| 10 | TiO2 | TiO2-2.316-at-780 | 96.82 | layer 18: 96.82 nm, 1.15 |
| 11 | SiO2 | SiO2-1.454-at-780 | 167.67 | layer 17: 167.67 nm, 1.25 |
| 12 | TiO2 | TiO2-2.316-at-780 | 101.03 | layer 16: 101.03 nm, 1.21 |
| 13 | SiO2 | SiO2-1.454-at-780 | 178.41 | layer 15: 178.41 nm, 1.33 |
| 14 | TiO2 | TiO2-2.316-at-780 | 84.19 | layer 14: 84.19 nm, 1.00 |
| 15 | SiO2 | SiO2-1.454-at-780 | 134.14 | layer 13: 134.14 nm, 1.00 |
| 16 | TiO2 | TiO2-2.316-at-780 | 84.19 | layer 12: 84.19 nm, 1.00 |
| 17 | SiO2 | SiO2-1.454-at-780 | 134.14 | layer 11: 134.14 nm, 1.00 |
| 18 | TiO2 | TiO2-2.316-at-780 | 84.19 | layer 10: 84.19 nm, 1.00 |
| 19 | SiO2 | SiO2-1.454-at-780 | 134.14 | layer 9: 134.14 nm, 1.00 |
| 20 | TiO2 | TiO2-2.316-at-780 | 84.19 | layer 8: 84.19 nm, 1.00 |
| 21 | SiO2 | SiO2-1.454-at-780 | 134.14 | layer 7: 134.14 nm, 1.00 |
| 22 | TiO2 | TiO2-2.316-at-780 | 84.19 | layer 6: 84.19 nm, 1.00 |
| 23 | SiO2 | SiO2-1.454-at-780 | 134.14 | layer 5: 134.14 nm, 1.00 |
| 24 | TiO2 | TiO2-2.316-at-780 | 84.19 | layer 4: 84.19 nm, 1.00 |
| 25 | SiO2 | SiO2-1.454-at-780 | 134.14 | layer 3: 134.14 nm, 1.00 |
| 26 | TiO2 | TiO2-2.316-at-780 | 84.19 | layer 2: 84.19 nm, 1.00 |
| 27 | Al2O3 | Al2O3-1.654-at-780 | 58.96 | layer 1: 58.96 nm, 0.50 |

## Materials

The patent prints thicknesses in nm and as parts of a quarter wave at 780 nm. The two together give the
index: 1.654, 2.316 and 1.454. The change with color comes from measured films, scaled to those values. The
plate is not named; N-BK7 is assumed, which matters little.

## Expected results

| id | quantity | over | nm | degrees | light | other substrate | source says | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|---|---|---|
| T_600nm | transmittance | at | 600 | 0 | mean |  | at least 80 % | 0 | printed | text above the table |
| T_700nm | transmittance | at | 700 | 0 | mean |  | at most 10 % | 0 | printed | text above the table |
| T_440nm_plot | transmittance | at | 440 | 0 | mean |  | equal 99.5 % | 3 | plot | Fig. 19 |
| T_467nm_plot | transmittance | at | 467 | 0 | mean |  | equal 91 % | 3 | plot | Fig. 19 |
| T_500nm_plot | transmittance | at | 500 | 0 | mean |  | equal 99.5 % | 3 | plot | Fig. 19 |
| T_552nm_plot | transmittance | at | 552 | 0 | mean |  | equal 88 % | 3 | plot | Fig. 19 |
| T_583nm_plot | transmittance | at | 583 | 0 | mean |  | equal 100 % | 3 | plot | Fig. 19 |
| T_623nm_plot | transmittance | at | 623 | 0 | mean |  | equal 84.5 % | 3 | plot | Fig. 19 |
| T_643nm_plot | transmittance | at | 643 | 0 | mean |  | equal 99.5 % | 3 | plot | Fig. 19 |
| T_665nm_plot | transmittance | at | 665 | 0 | mean |  | equal 49 % | 10 | plot | Fig. 19 |
| T_720nm_plot | transmittance | at | 720 | 0 | mean |  | equal 1.5 % | 2 | plot | Fig. 19 |
| T_754nm_plot | transmittance | at | 754 | 0 | mean |  | equal 8 % | 4 | plot | Fig. 19 |
| T_800nm_plot | transmittance | at | 800 | 0 | mean |  | equal 0 % | 1 | plot | Fig. 19 |

## Confidence

High. The curve in Figure 19 is followed with all its dips, and the edge falls within about 3 nm of the
printed one. That shift is why the reading at the last peak, 643 nm, misses.

## Notes

For two layers the two printed thicknesses differ a little: layer 16 (101.03 nm is 1.20 quarter waves,
printed 1.21) and layer 19 (147.55 nm is 1.10, printed 1.05). The thickness in nm is used. Real plates
reflect a further 4% or so on their other side.
