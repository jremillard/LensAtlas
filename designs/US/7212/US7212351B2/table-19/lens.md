# Zoom lens, 6 elements, 6.378 to 18.684 mm, f/3.03 to 5.88

- lens: US7212351B2/table-19
- source: US7212351B2
- example: Table 19, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.378 to 18.684
- f_number: 3.03 to 5.88
- half_field_deg: 30.75 to 10.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and image taking apparatus
using the same". It has 6 elements and 4 aspheric surfaces. The focal length is 6.378 to 18.684 mm
at f/3.03 to 5.88. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 6.378 | 3.027 | 30.75 | 9.87 | 7.294 | 0.463 |
| 2 | 10.937 | 4.043 | 18.25 | 3.902 | 6.919 | 3.559 |
| 3 | 18.684 | 5.885 | 10.85 | 0.725 | 6.287 | 9.344 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.542 | 1 | 1.883 / 40.76 | element 1 |
| 2 | 4.735 | 1.204 | air |  |
| 3 | 9.223 | 1.9 | 1.79491 / 25.63 | element 2 |
| 4 | 68.819 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 10.713 | 2.3 | 1.60738 / 56.81 | element 3, asphere |
| 7 | -18.391 | 0.7 | 1.80518 / 25.42 | element 4 |
| 8 | 28.012 | 2.263 | 1.497 / 81.54 | element 5 |
| 9 | -4.673 | d9 | air | asphere |
| 10 | -5.423 | 1 | 1.51633 / 64.14 | element 6, asphere |
| 11 | 471.117 | d11 | air |  |
| 12 | infinity | 0.86 | 1.53996 / 59.45 |  |
| 13 | infinity | 0.27 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.68 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -6.4913E-04 | -1.9359E-05 | 3.03E-07 | -6.0365E-08 |
| 6 | 0 | -1.8351E-03 | -4.6465E-05 | -9.0296E-06 | 0 |
| 9 | 0 | 3.1401E-04 | 9.6298E-06 | -6.4092E-06 | 4.6545E-07 |
| 10 | -12.3438 | -9.5794E-03 | 1.0572E-03 | -1.0738E-04 | 3.8669E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.378 | mm | 0.0255 | printed | lens table of Table 19 in text.md |
| f_2 | focal length | position 2 | 10.937 | mm | 0.0437 | printed | lens table of Table 19 in text.md |
| f_3 | focal length | position 3 | 18.684 | mm | 0.0747 | printed | lens table of Table 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
