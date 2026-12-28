# Dielectric mirror for visible light (cold mirror), 28 layers

<!-- Written by tools/coating_format.py from coating.json. Change that file, not this one. -->

- coating: US10133068B2/table-1-invention
- source: US10133068B2, Table 1, present invention
- type: dielectric-mirror
- layers: 28
- light comes from: air
- substrate: N-BK7
- response: 400 to 1000 nm in steps of 5 nm, 0 to 60 degrees in steps of 10, both sides
- confidence: medium
- read by: AI

Data: [coating.json](coating.json), [response.csv](response.csv)

## Description

Reflects visible light and lets the infrared through. Made for head-up displays, where the light from the
screen is polarized, so the patent controls the phase between the two polarizations and prints it as a
curve.

## Layers

From the side the light comes from to the substrate.

| layer | substance | material or index | thickness (nm) | printed in the source |
|---|---|---|---|---|
| 1 | SiO2 | SiO2 | 270.74 | layer 28: 270.74 nm |
| 2 | TiO2 | TiO2 | 21.32 | layer 27: 21.32 nm |
| 3 | SiO2 | SiO2 | 213.34 | layer 26: 213.34 nm |
| 4 | TiO2 | TiO2 | 24.91 | layer 25: 24.91 nm |
| 5 | SiO2 | SiO2 | 116.53 | layer 24: 116.53 nm |
| 6 | TiO2 | TiO2 | 24.03 | layer 23: 24.03 nm |
| 7 | SiO2 | SiO2 | 24.03 | layer 22: 24.03 nm |
| 8 | TiO2 | TiO2 | 55.99 | layer 21: 55.99 nm |
| 9 | SiO2 | SiO2 | 56.35 | layer 20: 56.35 nm |
| 10 | TiO2 | TiO2 | 104.79 | layer 19: 104.79 nm |
| 11 | SiO2 | SiO2 | 84.79 | layer 18: 84.79 nm |
| 12 | TiO2 | TiO2 | 50.39 | layer 17: 50.39 nm |
| 13 | SiO2 | SiO2 | 165.96 | layer 16: 165.96 nm |
| 14 | TiO2 | TiO2 | 43.74 | layer 15: 43.74 nm |
| 15 | SiO2 | SiO2 | 111.72 | layer 14: 111.72 nm |
| 16 | TiO2 | TiO2 | 65.28 | layer 13: 65.28 nm |
| 17 | SiO2 | SiO2 | 98.26 | layer 12: 98.26 nm |
| 18 | TiO2 | TiO2 | 50.13 | layer 11: 50.13 nm |
| 19 | SiO2 | SiO2 | 98.25 | layer 10: 98.25 nm |
| 20 | TiO2 | TiO2 | 40.92 | layer 9: 40.92 nm |
| 21 | SiO2 | SiO2 | 85.91 | layer 8: 85.91 nm |
| 22 | TiO2 | TiO2 | 51.05 | layer 7: 51.05 nm |
| 23 | SiO2 | SiO2 | 87.39 | layer 6: 87.39 nm |
| 24 | TiO2 | TiO2 | 51.27 | layer 5: 51.27 nm |
| 25 | SiO2 | SiO2 | 81.11 | layer 4: 81.11 nm |
| 26 | TiO2 | TiO2 | 33.33 | layer 3: 33.33 nm |
| 27 | SiO2 | SiO2 | 73.14 | layer 2: 73.14 nm |
| 28 | TiO2 | TiO2 | 19.2 | layer 1: 19.20 nm |

## Materials

The patent names titanium dioxide, silicon dioxide and glass but prints no index. The measured evaporated
titanium dioxide film and fused silica are used as they are, and N-BK7 for the glass.

## Expected results

| id | quantity | over | nm | degrees | light | other substrate | source says | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|---|---|---|
| R_average_visible | reflectance | average | 420 to 680 | 30 | mean |  | equal 91.8 % | 1 | printed | description of Fig. 3 |
| R_30deg_490nm | reflectance | at | 490 | 30 | mean |  | equal 95.9 % | 2 | plot | Fig. 3 |
| R_30deg_540nm | reflectance | at | 540 | 30 | mean |  | equal 94.8 % | 2 | plot | Fig. 3 |
| R_30deg_560nm | reflectance | at | 560 | 30 | mean |  | equal 94.4 % | 2 | plot | Fig. 3 |
| R_30deg_580nm | reflectance | at | 580 | 30 | mean |  | equal 95.5 % | 2 | plot | Fig. 3 |
| R_30deg_610nm | reflectance | at | 610 | 30 | mean |  | equal 95.3 % | 2 | plot | Fig. 3 |
| R_30deg_630nm | reflectance | at | 630 | 30 | mean |  | equal 95.5 % | 2 | plot | Fig. 3 |
| R_30deg_645nm | reflectance | at | 645 | 30 | mean |  | equal 94.9 % | 2 | plot | Fig. 3 |
| R_30deg_660nm | reflectance | at | 660 | 30 | mean |  | equal 92.5 % | 2 | plot | Fig. 3 |
| R_30deg_670nm | reflectance | at | 670 | 30 | mean |  | equal 88.6 % | 2 | plot | Fig. 3 |
| phase_30deg_480nm | phase difference | at | 480 | 30 | s minus p |  | equal 166 deg | 5 | plot | Fig. 4 |
| phase_30deg_500nm | phase difference | at | 500 | 30 | s minus p |  | equal 173 deg | 5 | plot | Fig. 4 |
| phase_30deg_510nm | phase difference | at | 510 | 30 | s minus p |  | equal 164.6 deg | 5 | plot | Fig. 4 |
| phase_30deg_520nm | phase difference | at | 520 | 30 | s minus p |  | equal 165.7 deg | 5 | plot | Fig. 4 |
| phase_30deg_550nm | phase difference | at | 550 | 30 | s minus p |  | equal 172.6 deg | 5 | plot | Fig. 4 |
| phase_30deg_565nm | phase difference | at | 565 | 30 | s minus p |  | equal 165.3 deg | 5 | plot | Fig. 4 |
| phase_30deg_590nm | phase difference | at | 590 | 30 | s minus p |  | equal 170 deg | 5 | plot | Fig. 4 |
| phase_30deg_650nm | phase difference | at | 650 | 30 | s minus p |  | equal 188 deg | 5 | plot | Fig. 4 |
| phase_30deg_675nm | phase difference | at | 675 | 30 | s minus p |  | equal 200 deg | 5 | plot | Fig. 4 |

## Confidence

Medium. Reflection and phase follow the printed curves, though the index had to be assumed. Titanium dioxide
differs from maker to maker: other published films move the reflection between 83 and 97%.

## Notes

The printed average of 91.8% is doubtful. The curve in the patent's own Figure 3 lies near 95% almost
everywhere, and so does the calculation.

The infrared readings of Figure 3 are left out: they seem to include about 4% from the back of the glass.

The "conventional product" in Table 1 does not give its printed curve and is not entered.
