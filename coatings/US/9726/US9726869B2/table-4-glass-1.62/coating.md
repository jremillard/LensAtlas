# Wide-band anti-reflection coating, 7 layers, for glass of index 1.62

<!-- Written by tools/coating_format.py from coating.json. Change that file, not this one. -->

- coating: US9726869B2/table-4-glass-1.62
- source: US9726869B2, Table 4, first column
- type: anti-reflection
- layers: 7
- light comes from: air
- substrate: 1.62
- response: 400 to 800 nm in steps of 10 nm, 0 to 80 degrees in steps of 10, both sides
- confidence: high
- read by: AI

Data: [coating.json](coating.json), [response.csv](response.csv)

## Description

An anti-reflection coating for camera lenses, from a Nikon zoom lens patent. The top layer is porous, made
by a sol-gel process. Its index of 1.26 is lower than any solid film has.

## Layers

From the side the light comes from to the substrate.

| layer | substance | material or index | thickness (nm) | printed in the source |
|---|---|---|---|---|
| 1 | MgF2+SiO2 | MgF2-SiO2-1.26-at-550 | 116.98 | 0.268λ, index 1.26 |
| 2 | ZrO2+TiO2 | ZrO2-TiO2-2.12-at-550 | 14.79 | 0.057λ, index 2.12 |
| 3 | Al2O3 | Al2O3-1.65-at-550 | 57 | 0.171λ, index 1.65 |
| 4 | ZrO2+TiO2 | ZrO2-TiO2-2.12-at-550 | 32.95 | 0.127λ, index 2.12 |
| 5 | Al2O3 | Al2O3-1.65-at-550 | 40.67 | 0.122λ, index 1.65 |
| 6 | ZrO2+TiO2 | ZrO2-TiO2-2.12-at-550 | 15.31 | 0.059λ, index 2.12 |
| 7 | Al2O3 | Al2O3-1.65-at-550 | 85.67 | 0.257λ, index 1.65 |

## Materials

The patent prints one index per material and no wavelength for it. It is taken at the design wavelength, 550
nm. The change with color comes from measured films, scaled to the printed index: titanium dioxide for the
mixture of titanium and zirconium oxide, aluminum oxide, and magnesium fluoride for the top layer. The glass
has the fixed index 1.62.

## Expected results

| id | quantity | over | nm | degrees | light | other substrate | source says | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|---|---|---|
| R_max_visible | reflectance | maximum | 420 to 720 | 0 | mean |  | at most 0.2 % | 0.01 | printed | text below Table 4 |
| R_0deg_460nm | reflectance | at | 460 | 0 | mean |  | equal 0.081 % | 0.05 | plot | Fig. 14 |
| R_0deg_480nm | reflectance | at | 480 | 0 | mean |  | equal 0.067 % | 0.05 | plot | Fig. 14 |
| R_0deg_520nm | reflectance | at | 520 | 0 | mean |  | equal 0.055 % | 0.05 | plot | Fig. 14 |
| R_0deg_560nm | reflectance | at | 560 | 0 | mean |  | equal 0.064 % | 0.05 | plot | Fig. 14 |
| R_0deg_620nm | reflectance | at | 620 | 0 | mean |  | equal 0.03 % | 0.05 | plot | Fig. 14 |
| R_0deg_680nm | reflectance | at | 680 | 0 | mean |  | equal 0.017 % | 0.05 | plot | Fig. 14 |
| R_0deg_720nm | reflectance | at | 720 | 0 | mean |  | equal 0.108 % | 0.05 | plot | Fig. 14 |
| R_0deg_740nm | reflectance | at | 740 | 0 | mean |  | equal 0.19 % | 0.05 | plot | Fig. 14 |

## Confidence

High. The shape and size of the reflection are right. In the figure three curves lie on top of each other
(glass 1.62, 1.74 and 1.85), so its readings are good to about 0.05 percentage points only. With one fixed
index per material the calculated reflection goes above the printed 0.2% at the ends of the range. With the
change of index with color it stays below, as printed. The reading at 740 nm misses by 0.02 percentage
points.

## Notes

Table 4 also has columns for glass of 1.74 and 1.85. They are not entered yet.
