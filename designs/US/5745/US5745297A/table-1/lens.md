# Projection lens for liquid crystal panels, table 1

- lens: US5745297A/table-1
- source: US5745297A
- example: Table 1 in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 53.093
- magnification: -0.0517
- wavelength_um: 0.5461
- reading: AI

## Description

A projection lens by Mitsubishi with a very long space behind the front group, so that a mirror fits
between. The table runs from the screen to the liquid crystal panel. The light leaves the panel
nearly parallel to the axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 967.464374 from surface 1.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 165.52714 | 7 | 1.4916 / 52.18 | element 1, asphere |
| 2 | 74.01253 | 10.59662 | air | asphere |
| 3 | 175.55911 | 4 | 1.624078 / 36.37 | element 2 |
| 4 | 48.87965 | 94.150033 | air |  |
| 5 | 162.49895 | 10 | 1.704438 / 30.05 | element 3 |
| 6 | -178.72209 | 1.179522 | air |  |
| 7 | infinity | 76.649699 | air | stop |
| 8 | -77.43779 | 4 | 1.85503 / 23.83 | element 4 |
| 9 | 155.54494 | 15.190829 | 1.699796 / 55.46 | element 5 |
| 10 | -74.00467 | 6.112814 | air |  |
| 11 | 124.75402 | 20.421727 | 1.625548 / 58.12 | element 6 |
| 12 | 1069.19832 | 12.361415 | air |  |
| 13 | 282.0647 | 9.045178 | 1.4916 / 52.18 | element 7, asphere |
| 14 | -179.00534 | 24.081147 | air | asphere |
| 15 | infinity | 71 | 1.518718 / 64.2 | prism of the color combiner |
| 16 | infinity | 16.746643 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.871832 | 3.48233E-07 | -2.86617E-11 | -1.26833E-15 | -6.2828E-18 |
| 2 | 0.214363 | -2.40877E-07 | 6.28894E-12 | -2.27856E-14 | -3.37752E-17 |
| 13 | 3.408659 | 4.87022E-07 | -5.2765E-10 | 1.92134E-13 | -1.69119E-17 |
| 14 | -15.361755 | 7.07278E-07 | -5.36487E-10 | 2.06217E-13 | -1.94171E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| d1_over_f | space between groups 1 and 2 divided by the focal length |  | 1.77329 |  | 0.00709316 | printed | Table 1, text.md |
| f2_over_f3 | focal length of group 2 divided by that of group 3 | surfaces 5 to 6 and 8 to 14 | 1.01413 |  | 0.00405652 | printed | Table 1, text.md |
| f1_over_f | focal length of group 1 divided by that of the lens | surfaces 1 to 4, size only | -1.44753 |  | 0.00579012 | printed | Table 1, text.md; printed without sign |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The magnification is calculated from the table: the screen is 19.3 times larger than the panel.
- The table was read by an AI from the text of the patent and traced before it was taken.
