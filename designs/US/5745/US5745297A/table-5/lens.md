# Projection lens for liquid crystal panels, table 5

- lens: US5745297A/table-5
- source: US5745297A
- example: Table 5 in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 53.503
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

- Object at a distance of 986.566115 from surface 1.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 625.48299 | 7 | 1.4916 / 52.18 | element 1, asphere |
| 2 | 100.22744 | 3 | air | asphere |
| 3 | 96.05606 | 4 | 1.624078 / 36.37 | element 2 |
| 4 | 35.72252 | 80 | air |  |
| 5 | 167.43434 | 4 | 1.704438 / 30.05 | element 3 |
| 6 | -105.39354 | 4 | air |  |
| 7 | infinity | 58.981009 | air | stop |
| 8 | -141.49324 | 4 | 1.85503 / 23.83 | element 4 |
| 9 | 53.73563 | 12.136041 | 1.699796 / 55.46 | element 5 |
| 10 | -534.11295 | 22.507176 | air |  |
| 11 | 119.12265 | 22.612512 | 1.625548 / 58.12 | element 6 |
| 12 | -118.97288 | 1 | air |  |
| 13 | -2651.82984 | 8 | 1.4916 / 52.18 | element 7, asphere |
| 14 | -183.39362 | 24.081147 | air | asphere |
| 15 | infinity | 71 | 1.518718 / 64.2 | prism of the color combiner |
| 16 | infinity | 17.116 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 43.340121 | 6.37201E-09 | -2.827E-10 | 2.47085E-14 | -1.74637E-17 |
| 2 | -3.076236 | -3.2371E-07 | -6.27088E-11 | -2.28034E-13 | 2.92215E-17 |
| 13 | -50 | 6.67262E-07 | -3.64287E-10 | 2.07556E-13 | -4.16817E-17 |
| 14 | -7.826167 | 1.25273E-06 | -3.53133E-10 | 2.18791E-13 | -3.866E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| d1_over_f | space between groups 1 and 2 divided by the focal length |  | 1.49524 |  | 0.00598096 | printed | Table 5, text.md |
| f2_over_f3 | focal length of group 2 divided by that of group 3 | surfaces 5 to 6 and 8 to 14 | 0.801646 |  | 0.003206584 | printed | Table 5, text.md |
| f1_over_f | focal length of group 1 divided by that of the lens | surfaces 1 to 4, size only | -1.24038 |  | 0.00496152 | printed | Table 5, text.md; printed without sign |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The magnification is calculated from the table: the screen is 19.3 times larger than the panel.
- The table was read by an AI from the text of the patent and traced before it was taken.
