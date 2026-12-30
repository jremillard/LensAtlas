# Projection lens for liquid crystal panels, table 4

- lens: US5745297A/table-4
- source: US5745297A
- example: Table 4 in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 53.571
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

- Object at a distance of 987.856323 from surface 1.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 697.6562 | 7 | 1.4916 / 52.18 | element 1, asphere |
| 2 | 103.71825 | 3 | air | asphere |
| 3 | 104.24967 | 4 | 1.624078 / 36.37 | element 2 |
| 4 | 36.89975 | 80 | air |  |
| 5 | 133.3896 | 4 | 1.704438 / 30.05 | element 3 |
| 6 | -123.1142 | 4 | air |  |
| 7 | infinity | 56.695088 | air | stop |
| 8 | -101.66776 | 4 | 1.85503 / 23.83 | element 4 |
| 9 | 61.08623 | 12.304455 | 1.699796 / 55.46 | element 5 |
| 10 | -171.99281 | 25.919892 | air |  |
| 11 | 125.03024 | 20.396452 | 1.625548 / 58.12 | element 6 |
| 12 | -132.09939 | 1 | air |  |
| 13 | -599.944 | 8 | 1.4916 / 52.18 | element 7, asphere |
| 14 | -154.91472 | 24.081147 | air | asphere |
| 15 | infinity | 71 | 1.518718 / 64.2 | prism of the color combiner |
| 16 | infinity | 16.746643 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 50 | 3.75097E-07 | -1.90533E-10 | 2.06083E-14 | -1.58279E-17 |
| 2 | -5.512232 | -4.40638E-07 | -2.20693E-11 | -1.52287E-13 | 1.12366E-17 |
| 13 | 3.781084 | 2.9494E-07 | -4.70126E-10 | 1.96879E-13 | -2.42641E-17 |
| 14 | -1.408881 | 9.80281E-07 | -4.98748E-10 | 2.0959E-13 | -2.43686E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| d1_over_f | space between groups 1 and 2 divided by the focal length |  | 1.49336 |  | 0.00597344 | printed | Table 4, text.md |
| f2_over_f3 | focal length of group 2 divided by that of group 3 | surfaces 5 to 6 and 8 to 14 | 0.79708 |  | 0.00318832 | printed | Table 4, text.md |
| f1_over_f | focal length of group 1 divided by that of the lens | surfaces 1 to 4, size only | -1.24802 |  | 0.00499208 | printed | Table 4, text.md; printed without sign |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The magnification is calculated from the table: the screen is 19.3 times larger than the panel.
- The table was read by an AI from the text of the patent and traced before it was taken.
