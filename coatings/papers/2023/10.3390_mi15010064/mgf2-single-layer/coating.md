# Single layer of magnesium fluoride

<!-- Written by tools/coating_format.py from coating.json. Change that file, not this one. -->

- coating: 10.3390_mi15010064/mgf2-single-layer
- source: 10.3390/mi15010064, single-layer coating of the lens
- type: anti-reflection
- layers: 1
- light comes from: air
- substrate: 1.48656
- response: 400 to 1000 nm in steps of 10 nm, 0 to 80 degrees in steps of 10, both sides
- confidence: high
- read by: AI

Data: [coating.json](coating.json), [response.csv](response.csv)

## Description

The classic lens coating: one layer, a quarter wave thick. It takes the reflection of ordinary glass from 4%
to about 1.5% and does better on glass with a high index. A good default for older lenses.

## Layers

From the side the light comes from to the substrate.

| layer | substance | material or index | thickness (nm) | printed in the source |
|---|---|---|---|---|
| 1 | MgF2 | MgF2-1.38-at-587.6 | 106.44 | quarter wave at 587.56 nm, index 1.38 |

## Materials

The paper gives 1.38. The change with color comes from the measured crystal, scaled to that value at 587.56
nm. The response is for N-FK51A glass with the fixed index 1.48656. For another glass, calculate it from the
layer.

## Expected results

| id | quantity | over | nm | degrees | light | other substrate | source says | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|---|---|---|
| R_N-FK51A | reflectance | at | 587.56 | 0 | mean |  | equal 1.518 % | 0.001 | printed | Table 6 |
| R_SF4 | reflectance | at | 587.56 | 0 | mean | 1.7552 | equal 0.166 % | 0.001 | printed | Table 6 |
| R_P-SF8 | reflectance | at | 587.56 | 0 | mean | 1.68893 | equal 0.36 % | 0.001 | printed | Table 6 |

## Confidence

High. The three printed reflections come out exactly. They are calculated values in the paper too, not
measurements.

## Notes

For SF4 the index 1.7552 is used. The lens table of the paper prints 1.7562, which would give 0.164%.
