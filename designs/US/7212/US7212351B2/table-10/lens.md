# Zoom lens, 6 elements, 6.456 to 18.55 mm, f/3.16 to 5.82

- lens: US7212351B2/table-10
- source: US7212351B2
- example: Table 10, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.456 to 18.55
- f_number: 3.16 to 5.82
- half_field_deg: 30.5 to 10.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and image taking apparatus
using the same". It has 6 elements and 4 aspheric surfaces. The focal length is 6.456 to 18.55 mm at
f/3.16 to 5.82. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 6.456 | 3.164 | 30.5 | 10.658 | 5.941 | 1.574 |
| 2 | 10.964 | 4.322 | 18.35 | 5.129 | 4.441 | 6.635 |
| 3 | 18.55 | 5.816 | 10.95 | 0.441 | 4.483 | 11.599 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.661 | 1 | 1.883 / 40.76 | element 1 |
| 2 | 5.028 | 1.169 | air |  |
| 3 | 11.374 | 1.9 | 1.79491 / 25.63 | element 2 |
| 4 | -150.535 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 4.83 | 2.3 | 1.497 / 81.54 | element 3 |
| 7 | -6.741 | 0.7 | 1.90366 / 31.31 | element 4 |
| 8 | -15.751 | 0.347 | air |  |
| 9 | -6.192 | 1.953 | 1.497 / 81.54 | element 5, asphere |
| 10 | -4.358 | d10 | air | asphere |
| 11 | -17.517 | 1 | 1.52542 / 55.78 | element 6, asphere |
| 12 | 14.588 | d12 | air |  |
| 13 | infinity | 0.86 | 1.53996 / 59.45 |  |
| 14 | infinity | 0.27 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -5.3086E-04 | -3.2502E-05 | 2.0814E-06 | -1.2613E-07 |
| 9 | 0 | -1.4389E-03 | 9.2876E-05 | 1.9238E-05 | 0 |
| 10 | 0 | 1.7222E-03 | 1.083E-04 | 1.1592E-05 | 3.9738E-07 |
| 11 | -3.4344 | 1.6615E-04 | -1.5432E-04 | 2.3481E-05 | -2.2777E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.456 | mm | 0.0258 | printed | lens table of Table 10 in text.md |
| f_2 | focal length | position 2 | 10.964 | mm | 0.0439 | printed | lens table of Table 10 in text.md |
| f_3 | focal length | position 3 | 18.55 | mm | 0.0742 | printed | lens table of Table 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
