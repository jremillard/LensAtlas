# Zoom lens, 7 elements, 6.8 to 32.47 mm, f/3.29 to 5.16

- lens: US7764438B2/example-5
- source: US7764438B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.8 to 32.47
- f_number: 3.29 to 5.16
- half_field_deg: 33.2 to 6.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 7 elements and 6 aspheric surfaces. The focal length is 6.8 to 32.47 mm at
f/3.29 to 5.16, with a half field of 33.2 to 6.49 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 6.8 | 3.29 | 33.195 | 1.1 | 6.883 | 3.107 | 5.769 |
| 2 | 10.1 | 3.66 | 20.82 | 3.458 | 4.857 | 3.981 | 6.902 |
| 3 | 14.95 | 3.99 | 13.885 | 5.878 | 3.232 | 4.857 | 7.98 |
| 4 | 22.1 | 4.44 | 9.455 | 7.996 | 2.045 | 8.23 | 7.637 |
| 5 | 32.47 | 5.16 | 6.485 | 9.456 | 1 | 13.689 | 6.106 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.042 | 0.9 | 1.92286 / 18.9 | element 1 |
| 2 | 12.868 | 3.469 | 1.497 / 81.54 | element 2 |
| 3 | -29.2 | d3 | air | asphere |
| 4 | -8.161 | 0.9 | 1.883 / 40.76 | element 3, asphere |
| 5 | 4.702 | 0.946 | air | asphere |
| 6 | 8.967 | 1.7 | 1.92286 / 18.9 | element 4 |
| 7 | 48.545 | d7 | air |  |
| 8 | infinity | 0.1 | air | stop |
| 9 | 4.77 | 3.834 | 1.72916 / 54.68 | element 5 |
| 10 | -14.556 | 0.9 | 1.84666 / 23.78 | element 6 |
| 11 | 16.141 | d11 | air | asphere |
| 12 | 27.554 | 1.9 | 1.7432 / 49.34 | element 7, asphere |
| 13 | -41.037 | d13 | air | asphere |
| 14 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -6.549 | 3.54953E-05 | 9.31006E-08 | -8.16434E-09 | 1.01788E-10 | 0 |
| 4 | -16.672 | -1.93339E-03 | 6.97597E-05 | 4.85947E-06 | -4.15553E-07 | 7.98697E-09 |
| 5 | -0.229 | 1.24912E-04 | -3.8668E-04 | 4.82554E-05 | -1.99103E-06 | 0 |
| 11 | -10.633 | 3.28941E-03 | 5.5432E-05 | 4.25192E-05 | -3.07332E-06 | 0 |
| 12 | 1.413 | -3.30498E-04 | 1.09389E-05 | -4.33644E-06 | 1.24136E-07 | 0 |
| 13 | -469.916 | -9.41535E-04 | 4.48707E-05 | -4.94893E-06 | 1.21165E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.8 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 10.1 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 14.95 | mm | 0.0598 | printed | lens table of Example 5 in text.md |
| f_4 | focal length | position 4 | 22.1 | mm | 0.0884 | printed | lens table of Example 5 in text.md |
| f_5 | focal length | position 5 | 32.47 | mm | 0.13 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
