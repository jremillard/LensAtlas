# Protected silver mirror with raised reflection

<!-- Written by tools/coating_format.py from coating.json. Change that file, not this one. -->

- coating: 10.3390_nano12071054/silver-130nm
- source: 10.3390/nano12071054, 130 nm of silver
- type: metal-mirror
- layers: 8
- light comes from: air
- substrate: N-BK7
- response: 400 to 1000 nm in steps of 10 nm, 0 to 80 degrees in steps of 10, both sides
- confidence: medium
- read by: AI

Data: [coating.json](coating.json), [response.csv](response.csv)

## Description

A silver mirror on glass. Thin layers above the silver protect it from tarnish and raise its reflection.

## Layers

From the side the light comes from to the substrate.

| layer | substance | material or index | thickness (nm) | printed in the source |
|---|---|---|---|---|
| 1 | TiO2 | TiO2-2.443-at-380 | 12.2 | 12.2 nm |
| 2 | SiO2 | SiO2 | 91.2 | 91.2 nm |
| 3 | TiO2 | TiO2-2.443-at-380 | 49.5 | 49.5 nm |
| 4 | SiO2 | SiO2 | 54.1 | 54.1 nm |
| 5 | Al2O3 | Al2O3 | 5 | 5 nm |
| 6 | Ag | Ag | 130 | 130 nm |
| 7 | Al2O3 | Al2O3 | 20 | 20 nm |
| 8 | SiO2 | SiO2 | 46.8 | 46.8 nm |

## Materials

The paper prints 2.443 and 1.468 at 380 nm. The higher one is used for titanium dioxide; the paper seems to
swap the two names. Silver is a measured film from another paper. The glass is B270, a crown glass; N-BK7 is
used and makes no difference, because no light gets through the silver.

## Expected results

| id | quantity | over | nm | degrees | light | other substrate | source says | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|---|---|---|
| R_min_design | reflectance | minimum | 450 to 1000 | 0 | mean |  | at least 98 % | 0.1 | printed | section 2.2, "better than 98%" |
| R_average | reflectance | average | 400 to 1000 | 0 | mean |  | equal 98 % | 1 | printed | abstract, "about 98%" |

## Confidence

Medium. The two printed values are round numbers from a simulation, so they check little. Other published
silver data move the average between 98.5 and 99.1%. Aged silver reflects less.

## Notes

Table 2 of the paper prints 97.43, 97.83 and 97.85% at 500 nm for 86, 130 and 200 nm of silver. Those are
values of the bare silver film: a film with the index 0.050 + 2.87i gives 97.43, 97.84 and 97.86%, without
the layers above it. The full mirror reflects more.

The paper also measured samples after a test in sulfur vapor: about 90% on average with 130 nm of silver and
97% with 200 nm. That is damage, not the coating as designed.
