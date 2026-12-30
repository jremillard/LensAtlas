# Projection lens for liquid crystal panels, table 2

- lens: US5745297A/table-2
- source: US5745297A
- example: Table 2 in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 51.764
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

- Object at a distance of 933.14923 from surface 1.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 189.20613 | 7 | 1.4916 / 52.18 | element 1, asphere |
| 2 | 82.20601 | 14.640944 | air | asphere |
| 3 | 64.13847 | 10 | 1.624078 / 36.37 | element 2 |
| 4 | 31.48899 | 87.428339 | air |  |
| 5 | -435.11989 | 4 | 1.704438 / 30.05 | element 3 |
| 6 | -69.06224 | 4 | air |  |
| 7 | infinity | 73.618513 | air | stop |
| 8 | -93.28396 | 4 | 1.85503 / 23.83 | element 4 |
| 9 | 119.01278 | 12.753661 | 1.699796 / 55.46 | element 5 |
| 10 | -181.32392 | 1.002617 | air |  |
| 11 | 101.43707 | 18.03135 | 1.625548 / 58.12 | element 6 |
| 12 | -288.17952 | 7.105809 | air |  |
| 13 | -390.5323 | 11.441748 | 1.4916 / 52.18 | element 7, asphere |
| 14 | -70.10121 | 24.081147 | air | asphere |
| 15 | infinity | 71 | 1.518718 / 64.2 | prism of the color combiner |
| 16 | infinity | 16.746643 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -9.170244 | 1.28213E-07 | -8.96149E-11 | 2.38638E-14 | -8.15504E-18 |
| 2 | -1.336104 | -5.45947E-07 | -4.70375E-11 | -6.24315E-14 | 8.78089E-18 |
| 13 | 50 | 1.05385E-08 | -5.42706E-10 | 1.88474E-13 | -1.41472E-17 |
| 14 | -0.805454 | 8.1125E-07 | -5.48988E-10 | 2.17363E-13 | -2.70582E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| d1_over_f | space between groups 1 and 2 divided by the focal length |  | 1.68897 |  | 0.00675588 | printed | Table 2, text.md |
| f2_over_f3 | focal length of group 2 divided by that of group 3 | surfaces 5 to 6 and 8 to 14 | 1.05074 |  | 0.00420296 | printed | Table 2, text.md |
| f1_over_f | focal length of group 1 divided by that of the lens | surfaces 1 to 4, size only | -1.49329 |  | 0.00597316 | printed | Table 2, text.md; printed without sign |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The magnification is calculated from the table: the screen is 19.3 times larger than the panel.
- The table prints 288.17952 for the radius of surface 12, without a minus sign. With -288.17952 the
  three printed ratios (1.68897, 1.05074 and 1.49329) follow; with the printed sign they come out as
  1.080, 0.550 and 0.955.
- The table was read by an AI from the text of the patent and traced before it was taken.
