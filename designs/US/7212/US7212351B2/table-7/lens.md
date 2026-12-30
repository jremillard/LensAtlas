# Zoom lens, 5 elements, 6.464 to 18.42 mm, f/3.33 to 5.62

- lens: US7212351B2/table-7
- source: US7212351B2
- example: Table 7, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.464 to 18.42
- f_number: 3.33 to 5.62
- half_field_deg: 31.55 to 11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and image taking apparatus
using the same". It has 5 elements and 3 aspheric surfaces. The focal length is 6.464 to 18.42 mm at
f/3.33 to 5.62. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 |
|---|---|---|---|---|---|---|
| 1 | 6.464 | 3.325 | 31.55 | 11.236 | 5.859 | 2.143 |
| 2 | 10.398 | 4.069 | 19.35 | 4.782 | 5.907 | 4.576 |
| 3 | 18.42 | 5.623 | 11 | 0.225 | 5.871 | 9.755 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1509.343 | 1 | 1.8061 / 40.92 | element 1 |
| 2 | 4.505 | 0.814 | air | asphere |
| 3 | 6.136 | 1.9 | 1.7552 / 27.51 | element 2 |
| 4 | 23.672 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 5.02 | 2.3 | 1.497 / 81.54 | element 3, asphere |
| 7 | -4.305 | 0.7 | 1.90366 / 31.31 | element 4 |
| 8 | -6.592 | d8 | air |  |
| 9 | -3.141 | 1 | 1.6935 / 53.21 | element 5, asphere |
| 10 | -4.676 | d10 | air |  |
| 11 | infinity | 0.86 | 1.53996 / 59.45 |  |
| 12 | infinity | 0.27 | air |  |
| 13 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.68 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -4.1673E-04 | -4.5309E-05 | 2.0852E-06 | -1.952E-07 |
| 6 | 0 | -7.8656E-04 | -9.4142E-05 | 1.0613E-05 | -3E-07 |
| 9 | -0.9738 | -4.2198E-03 | -1.5162E-04 | -6.3744E-05 | 5.736E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.464 | mm | 0.0259 | printed | lens table of Table 7 in text.md |
| f_2 | focal length | position 2 | 10.398 | mm | 0.0416 | printed | lens table of Table 7 in text.md |
| f_3 | focal length | position 3 | 18.42 | mm | 0.0737 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
