# Zoom lens, 9 elements, 6.58 to 31.96 mm, f/3.02 to 5.23

- lens: US7764439B2/example-6
- source: US7764439B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.58 to 31.96
- f_number: 3.02 to 5.23
- half_field_deg: 32.67 to 6.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 9 elements and 7 aspheric surfaces. The focal length is 6.58 to 31.96 mm at
f/3.02 to 5.23, with a half field of 32.67 to 6.55 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 8 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 6.58 | 3.02 | 32.67 | 1.08 | 10.06 | 2.8 | 1.49 |
| 2 | 10.2 | 3.32 | 20.33 | 4.68 | 5.62 | 1.82 | 3.52 |
| 3 | 16.41 | 3.79 | 12.72 | 8.95 | 2.76 | 2.69 | 4.43 |
| 4 | 22.7 | 4.28 | 9.185 | 12.21 | 2.19 | 6.52 | 2.27 |
| 5 | 31.96 | 5.23 | 6.55 | 13.22 | 0.7 | 10.17 | 1.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.082 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 13.655 | 3.4 | 1.497 / 81.54 | element 2 |
| 3 | -139.714 | d3 | air |  |
| 4 | -17.102 | 1 | 1.8061 / 40.92 | element 3, asphere |
| 5 | 4.974 | 1.11 | air | asphere |
| 6 | 8.009 | 1.8 | 1.92286 / 20.88 | element 4 |
| 7 | 22.1 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.114 | 1.5 | 1.52249 / 59.84 | element 5, asphere |
| 10 | -78.26 | 0.1 | air | asphere |
| 11 | 13.279 | 0.5 | 1.6668 / 33.05 | element 6 |
| 12 | 3.029 | 1.7 | 1.60311 / 60.64 | element 7 |
| 13 | -23.913 | 1.67 | air |  |
| 14 | -27.589 | 0.8 | 1.6935 / 53.21 | element 8, asphere |
| 15 | 5.047 | d15 | air | asphere |
| 16 | 8.929 | 1.8 | 1.6228 / 57.05 | element 9 |
| 17 | 46.438 | d17 | air | asphere |
| 18 | infinity | 0.53 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0.462 | 1.57936E-05 | 1.18959E-05 | -4.27812E-07 | 6.30369E-09 |
| 5 | 0 | -7.43812E-04 | -5.73906E-06 | -6.46247E-07 | -3.83737E-08 |
| 9 | 0 | -9.7764E-04 | -5.31689E-05 | -7.30852E-06 | 3.86874E-07 |
| 10 | -858.8 | 2.33917E-04 | 1.30319E-05 | -1.13148E-05 | 8.11961E-07 |
| 14 | 148.407 | -4.59299E-03 | -2.84914E-05 | -3.8847E-05 | 1.24819E-05 |
| 15 | 0 | -2.18686E-03 | -3.81331E-08 | 4.84203E-05 | -4.19607E-06 |
| 17 | 0 | -1.43002E-04 | -1.669E-05 | 1.8076E-07 | 3.97325E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.58 | mm | 0.0263 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 10.2 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 16.41 | mm | 0.0656 | printed | lens table of Example 6 in text.md |
| f_4 | focal length | position 4 | 22.7 | mm | 0.0908 | printed | lens table of Example 6 in text.md |
| f_5 | focal length | position 5 | 31.96 | mm | 0.128 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
