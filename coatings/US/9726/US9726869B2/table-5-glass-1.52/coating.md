# Wide-band anti-reflection coating, 5 layers, for glass of index 1.52

<!-- Written by tools/coating_format.py from coating.json. Change that file, not this one. -->

- coating: US9726869B2/table-5-glass-1.52
- source: US9726869B2, Table 5, second column
- type: anti-reflection
- layers: 5
- light comes from: air
- substrate: N-BK7
- response: 400 to 800 nm in steps of 10 nm, 0 to 80 degrees in steps of 10, both sides
- confidence: high
- read by: AI

Data: [coating.json](coating.json), [response.csv](response.csv)

## Description

An anti-reflection coating for camera lenses, from a Nikon zoom lens patent. The top layer is porous, made
by a sol-gel process. Its index of 1.26 is lower than any solid film has. It also stays low at steep angles.

## Layers

From the side the light comes from to the substrate.

| layer | substance | material or index | thickness (nm) | printed in the source |
|---|---|---|---|---|
| 1 | MgF2+SiO2 | MgF2-SiO2-1.26-at-550 | 117.42 | 0.269λ, index 1.26 |
| 2 | ZrO2+TiO2 | ZrO2-TiO2-2.12-at-550 | 11.16 | 0.043λ, index 2.12 |
| 3 | Al2O3 | Al2O3-1.65-at-550 | 72.33 | 0.217λ, index 1.65 |
| 4 | ZrO2+TiO2 | ZrO2-TiO2-2.12-at-550 | 17.12 | 0.066λ, index 2.12 |
| 5 | Al2O3 | Al2O3-1.65-at-550 | 96.67 | 0.29λ, index 1.65 |

## Materials

The patent prints one index per material and no wavelength for it. It is taken at the design wavelength, 550
nm. The change with color comes from measured films, scaled to the printed index: titanium dioxide for the
mixture of titanium and zirconium oxide, aluminum oxide, and magnesium fluoride for the top layer. The glass
is N-BK7, which has 1.52.

## Expected results

| id | quantity | over | nm | degrees | light | other substrate | source says | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|---|---|---|
| R_max_visible | reflectance | maximum | 420 to 720 | 0 | mean |  | at most 0.2 % | 0.01 | printed | text below Table 5 |
| R_0deg_420nm | reflectance | at | 420 | 0 | mean |  | equal 0.037 % | 0.04 | plot | Fig. 15 |
| R_0deg_440nm | reflectance | at | 440 | 0 | mean |  | equal 0.075 % | 0.04 | plot | Fig. 15 |
| R_0deg_460nm | reflectance | at | 460 | 0 | mean |  | equal 0.118 % | 0.04 | plot | Fig. 15 |
| R_0deg_480nm | reflectance | at | 480 | 0 | mean |  | equal 0.102 % | 0.04 | plot | Fig. 15 |
| R_0deg_500nm | reflectance | at | 500 | 0 | mean |  | equal 0.073 % | 0.04 | plot | Fig. 15 |
| R_0deg_520nm | reflectance | at | 520 | 0 | mean |  | equal 0.054 % | 0.04 | plot | Fig. 15 |
| R_0deg_540nm | reflectance | at | 540 | 0 | mean |  | equal 0.045 % | 0.04 | plot | Fig. 15 |
| R_0deg_560nm | reflectance | at | 560 | 0 | mean |  | equal 0.043 % | 0.04 | plot | Fig. 15 |
| R_0deg_580nm | reflectance | at | 580 | 0 | mean |  | equal 0.044 % | 0.04 | plot | Fig. 15 |
| R_0deg_600nm | reflectance | at | 600 | 0 | mean |  | equal 0.043 % | 0.04 | plot | Fig. 15 |
| R_0deg_620nm | reflectance | at | 620 | 0 | mean |  | equal 0.037 % | 0.04 | plot | Fig. 15 |
| R_0deg_640nm | reflectance | at | 640 | 0 | mean |  | equal 0.028 % | 0.04 | plot | Fig. 15 |
| R_0deg_660nm | reflectance | at | 660 | 0 | mean |  | equal 0.023 % | 0.04 | plot | Fig. 15 |
| R_0deg_680nm | reflectance | at | 680 | 0 | mean |  | equal 0.051 % | 0.04 | plot | Fig. 15 |
| R_0deg_700nm | reflectance | at | 700 | 0 | mean |  | equal 0.09 % | 0.04 | plot | Fig. 15 |
| R_0deg_720nm | reflectance | at | 720 | 0 | mean |  | equal 0.161 % | 0.04 | plot | Fig. 15 |
| R_0deg_740nm | reflectance | at | 740 | 0 | mean |  | equal 0.263 % | 0.04 | plot | Fig. 15 |
| R_0deg_760nm | reflectance | at | 760 | 0 | mean |  | equal 0.392 % | 0.04 | plot | Fig. 15 |
| R_0deg_780nm | reflectance | at | 780 | 0 | mean |  | equal 0.554 % | 0.04 | plot | Fig. 15 |
| R_45deg_440nm | reflectance | at | 440 | 45 | mean |  | equal 0.268 % | 0.04 | plot | Fig. 16 |
| R_45deg_480nm | reflectance | at | 480 | 45 | mean |  | equal 0.318 % | 0.04 | plot | Fig. 16 |
| R_45deg_520nm | reflectance | at | 520 | 45 | mean |  | equal 0.374 % | 0.04 | plot | Fig. 16 |
| R_45deg_560nm | reflectance | at | 560 | 45 | mean |  | equal 0.402 % | 0.04 | plot | Fig. 16 |
| R_45deg_600nm | reflectance | at | 600 | 45 | mean |  | equal 0.44 % | 0.04 | plot | Fig. 16 |
| R_45deg_660nm | reflectance | at | 660 | 45 | mean |  | equal 0.724 % | 0.04 | plot | Fig. 16 |
| R_45deg_700nm | reflectance | at | 700 | 45 | mean |  | equal 1.122 % | 0.04 | plot | Fig. 16 |
| R_45deg_740nm | reflectance | at | 740 | 45 | mean |  | equal 1.748 % | 0.07 | plot | Fig. 16 |
| R_45deg_760nm | reflectance | at | 760 | 45 | mean |  | equal 2.138 % | 0.09 | plot | Fig. 16 |
| R_60deg_440nm | reflectance | at | 440 | 60 | mean |  | equal 1.935 % | 0.08 | plot | Fig. 16 |
| R_60deg_460nm | reflectance | at | 460 | 60 | mean |  | equal 2.065 % | 0.08 | plot | Fig. 16 |
| R_60deg_480nm | reflectance | at | 480 | 60 | mean |  | equal 2.169 % | 0.09 | plot | Fig. 16 |
| R_60deg_500nm | reflectance | at | 500 | 60 | mean |  | equal 2.258 % | 0.09 | plot | Fig. 16 |
| R_60deg_520nm | reflectance | at | 520 | 60 | mean |  | equal 2.343 % | 0.09 | plot | Fig. 16 |
| R_60deg_560nm | reflectance | at | 560 | 60 | mean |  | equal 2.396 % | 0.1 | plot | Fig. 16 |
| R_60deg_600nm | reflectance | at | 600 | 60 | mean |  | equal 2.651 % | 0.11 | plot | Fig. 16 |
| R_60deg_660nm | reflectance | at | 660 | 60 | mean |  | equal 3.565 % | 0.14 | plot | Fig. 16 |
| R_60deg_700nm | reflectance | at | 700 | 60 | mean |  | equal 4.435 % | 0.18 | plot | Fig. 16 |

## Confidence

High. The calculated curve lies on the printed one: typically 0.01 percentage points apart straight on, and
close at 45 and 60 degrees too. With one fixed index per material the straight-on difference is about five
times as large (root mean square). Two readings at 45 degrees miss their tolerance by less than 0.05
percentage points.

## Notes

Table 5 also has a column for glass of 1.46. It is not entered yet.
