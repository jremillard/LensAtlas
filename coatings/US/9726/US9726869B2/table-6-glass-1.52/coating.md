# Conventional anti-reflection coating, 7 layers, for glass of index 1.52

<!-- Written by tools/coating_format.py from coating.json. Change that file, not this one. -->

- coating: US9726869B2/table-6-glass-1.52
- source: US9726869B2, Table 6
- type: anti-reflection
- layers: 7
- light comes from: air
- substrate: N-BK7
- response: 400 to 800 nm in steps of 10 nm, 0 to 80 degrees in steps of 10, both sides
- confidence: high
- read by: AI

Data: [coating.json](coating.json), [response.csv](response.csv)

## Description

The usual kind of camera lens coating: solid films only, deposited in vacuum. The patent prints it as the
conventional design that its porous coatings are compared with. A good default for a modern lens whose
coating is unknown.

## Layers

From the side the light comes from to the substrate.

| layer | substance | material or index | thickness (nm) | printed in the source |
|---|---|---|---|---|
| 1 | MgF2 | MgF2-1.39-at-550 | 96.15 | 0.243λ, index 1.39 |
| 2 | ZrO2+TiO2 | ZrO2-TiO2-2.12-at-550 | 30.87 | 0.119λ, index 2.12 |
| 3 | Al2O3 | Al2O3-1.65-at-550 | 19 | 0.057λ, index 1.65 |
| 4 | ZrO2+TiO2 | ZrO2-TiO2-2.12-at-550 | 57.08 | 0.22λ, index 2.12 |
| 5 | Al2O3 | Al2O3-1.65-at-550 | 21.33 | 0.064λ, index 1.65 |
| 6 | ZrO2+TiO2 | ZrO2-TiO2-2.12-at-550 | 14.79 | 0.057λ, index 2.12 |
| 7 | Al2O3 | Al2O3-1.65-at-550 | 64.33 | 0.193λ, index 1.65 |

## Materials

The patent prints one index per material and no wavelength for it. It is taken at the design wavelength, 550
nm. The change with color comes from measured films, scaled to the printed index: titanium dioxide for the
mixture of titanium and zirconium oxide, aluminum oxide, and magnesium fluoride for the top layer. The glass
is N-BK7, which has 1.52.

## Expected results

| id | quantity | over | nm | degrees | light | other substrate | source says | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|---|---|---|
| R_0deg_440nm | reflectance | at | 440 | 0 | mean |  | equal 0.103 % | 0.04 | plot | Fig. 17 |
| R_0deg_460nm | reflectance | at | 460 | 0 | mean |  | equal 0.129 % | 0.04 | plot | Fig. 17 |
| R_0deg_480nm | reflectance | at | 480 | 0 | mean |  | equal 0.125 % | 0.04 | plot | Fig. 17 |
| R_0deg_520nm | reflectance | at | 520 | 0 | mean |  | equal 0.189 % | 0.04 | plot | Fig. 17 |
| R_0deg_560nm | reflectance | at | 560 | 0 | mean |  | equal 0.329 % | 0.04 | plot | Fig. 17 |
| R_0deg_580nm | reflectance | at | 580 | 0 | mean |  | equal 0.366 % | 0.04 | plot | Fig. 17 |
| R_0deg_620nm | reflectance | at | 620 | 0 | mean |  | equal 0.357 % | 0.04 | plot | Fig. 17 |
| R_0deg_640nm | reflectance | at | 640 | 0 | mean |  | equal 0.325 % | 0.04 | plot | Fig. 17 |
| R_0deg_680nm | reflectance | at | 680 | 0 | mean |  | equal 0.29 % | 0.04 | plot | Fig. 17 |
| R_0deg_720nm | reflectance | at | 720 | 0 | mean |  | equal 0.416 % | 0.04 | plot | Fig. 17 |
| R_0deg_740nm | reflectance | at | 740 | 0 | mean |  | equal 0.57 % | 0.06 | plot | Fig. 17 |
| R_0deg_760nm | reflectance | at | 760 | 0 | mean |  | equal 0.796 % | 0.08 | plot | Fig. 17 |
| R_30deg_440nm | reflectance | at | 440 | 30 | mean |  | equal 0.12 % | 0.04 | plot | Fig. 18 |
| R_30deg_460nm | reflectance | at | 460 | 30 | mean |  | equal 0.172 % | 0.04 | plot | Fig. 18 |
| R_30deg_480nm | reflectance | at | 480 | 30 | mean |  | equal 0.249 % | 0.04 | plot | Fig. 18 |
| R_30deg_520nm | reflectance | at | 520 | 30 | mean |  | equal 0.449 % | 0.04 | plot | Fig. 18 |
| R_30deg_580nm | reflectance | at | 580 | 30 | mean |  | equal 0.618 % | 0.06 | plot | Fig. 18 |
| R_30deg_680nm | reflectance | at | 680 | 30 | mean |  | equal 0.536 % | 0.05 | plot | Fig. 18 |
| R_30deg_720nm | reflectance | at | 720 | 30 | mean |  | equal 0.919 % | 0.09 | plot | Fig. 18 |
| R_45deg_440nm | reflectance | at | 440 | 45 | mean |  | equal 0.639 % | 0.06 | plot | Fig. 18 |
| R_45deg_460nm | reflectance | at | 460 | 45 | mean |  | equal 0.761 % | 0.08 | plot | Fig. 18 |
| R_45deg_480nm | reflectance | at | 480 | 45 | mean |  | equal 0.935 % | 0.09 | plot | Fig. 18 |
| R_45deg_520nm | reflectance | at | 520 | 45 | mean |  | equal 1.26 % | 0.13 | plot | Fig. 18 |
| R_45deg_560nm | reflectance | at | 560 | 45 | mean |  | equal 1.328 % | 0.13 | plot | Fig. 18 |
| R_45deg_580nm | reflectance | at | 580 | 45 | mean |  | equal 1.28 % | 0.13 | plot | Fig. 18 |
| R_45deg_620nm | reflectance | at | 620 | 45 | mean |  | equal 1.17 % | 0.12 | plot | Fig. 18 |
| R_45deg_640nm | reflectance | at | 640 | 45 | mean |  | equal 1.189 % | 0.12 | plot | Fig. 18 |
| R_45deg_660nm | reflectance | at | 660 | 45 | mean |  | equal 1.285 % | 0.13 | plot | Fig. 18 |
| R_45deg_680nm | reflectance | at | 680 | 45 | mean |  | equal 1.464 % | 0.15 | plot | Fig. 18 |
| R_45deg_720nm | reflectance | at | 720 | 45 | mean |  | equal 2.138 % | 0.21 | plot | Fig. 18 |
| R_60deg_480nm | reflectance | at | 480 | 60 | mean |  | equal 4.14 % | 0.41 | plot | Fig. 18 |
| R_60deg_560nm | reflectance | at | 560 | 60 | mean |  | equal 4.603 % | 0.46 | plot | Fig. 18 |
| R_60deg_580nm | reflectance | at | 580 | 60 | mean |  | equal 4.476 % | 0.45 | plot | Fig. 18 |
| R_60deg_660nm | reflectance | at | 660 | 60 | mean |  | equal 4.92 % | 0.49 | plot | Fig. 18 |

## Confidence

High. It follows the printed curves at 0, 30, 45 and 60 degrees. The 60-degree curve leaves the chart at 5%,
near 665 nm. The two readings that miss are at the red end, at 720 and 760 nm, and are 0.1 percentage points
off.
