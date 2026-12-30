# Viewfinder, 9 elements, angular magnification 0.313 to 2.02

- lens: US6711356B2/example-3
- source: US6711356B2
- example: Example 3 in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 30.5 to 4.8
- wavelength_um: 0.5461
- reading: AI

## Description

A viewfinder by Minolta Co., Ltd. from the patent "Real-image variable-magnification viewfinder". It
has 9 elements, 8 of the surfaces are aspheric. The angular magnification is 0.313 to 2.02. The
table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 | d8 |
|---|---|---|---|---|---|---|
| 1 | 0.3128 | 30.5 | 0.558251 | 10.3544 | 0.3 | 0.3 |
| 2 | 2.02215 | 4.8 | 5.7047 | 0.5023 | 1.6144 | 3.6912 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.3975 | 1.62583 | 1.49329 / 57.82 | element 1, asphere |
| 2 | -9.20107 | d2 | air | asphere |
| 3 | -5.34791 | 0.8 | 1.53799 / 39.7 | element 2, asphere |
| 4 | 3.70432 | d4 | air | asphere |
| 5 | 6.44143 | 2.16149 | 1.52438 / 52.2 | element 3, asphere |
| 6 | -4.94325 | d6 | air | asphere |
| 7 | -11.8998 | 0.8 | 1.62627 / 24.01 | element 4, asphere |
| 8 | infinity | d8 | air |  |
| 9 | infinity | 17.0012 | 1.58779 / 30.48 | element 5 |
| 10 | infinity | 0.7 | air |  |
| 11 | infinity | 0.45 | 1.51872 / 64.2 | element 6 |
| 12 | infinity | 0.45 | 1.51872 / 64.2 | element 7 |
| 13 | infinity | 1.5 | air |  |
| 14 | 9.7316 | 24.0334 | 1.49329 / 57.82 | element 8 |
| 15 | infinity | 0.3 | air |  |
| 16 | 12.3579 | 1.65 | 1.49329 / 57.82 | element 9 |
| 17 | -37.4822 | 11 | air | asphere |
| 18 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 3.418 | 3.0567E-04 | -1.8229E-05 | 4.9808E-07 | 0 | 0 |
| 2 | -4.74377 | 4.6384E-04 | -2.4408E-05 | 6.3435E-07 | 0 | 0 |
| 3 | -0.876847 | -1.413E-04 | 1.2927E-04 | -3.9191E-06 | 0 | 6E-09 |
| 4 | -4.49987 | 1.44005E-03 | -1.3152E-04 | 1.1902E-05 | 0 | 0 |
| 5 | -6.34506 | 2.03638E-03 | 8.8331E-07 | 8.2896E-07 | 0 | 0 |
| 6 | -3.20362 | -9.919E-04 | 2.6123E-04 | -1.2871E-05 | 0 | 0 |
| 7 | 2.33942 | 3.9883E-04 | 1.1145E-04 | -1.3402E-05 | 0 | 0 |
| 17 | 0.4 | 2.1716E-04 | 2.4847E-06 | -7.9278E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_2W | lateral magnification of the second lens unit | position 1 | -0.523 |  | 0.02 | printed | table 7 in text.md |
| m_3W | lateral magnification of the third and fourth lens unit together | position 1 | -0.807 |  | 0.02 | printed | table 7 in text.md |
| m_2T | lateral magnification of the second lens unit | position 2 | -1.632 |  | 0.045 | printed | table 7 in text.md |
| m_3T | lateral magnification of the third and fourth lens unit together | position 2 | -1.673 |  | 0.06 | printed | table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Index at the e line, 546.1 nm.
- The printed magnifications of the lens units follow within 2 %, and better if the first lens has
  the index 1.4913 of the d line instead of 1.49329; so they seem to be calculated for another
  color.
- The image lies in the stated frame inside the prisms, which are drawn unfolded.
- With the printed numbers the light leaves with -0.97, 0.38 dioptres for a distant object.
- The patent prints .epsilon. = 1 + K. The table has K.
- The table was read by an AI from the text of the patent and traced before it was taken.
