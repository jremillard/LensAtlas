# Zoom lens, 24 elements, 9.61 mm, f/1.8

- lens: US12754404B2/example-7
- source: US12754404B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 24
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.61
- f_number: 1.8
- half_field_deg: 29.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and imaging apparatus including the
same". It has 24 elements and 2 aspheric surfaces. The focal length is 9.61 mm at f/1.8, with a half
field of 29.79 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 29.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.79 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -257.691 | 1.5 | 1.76634 / 35.8 | element 1 |
| 2 | 221.635 | 2.4 | air |  |
| 3 | 334.07 | 8.57 | 1.43387 / 95.1 | element 2 |
| 4 | -186.688 | 0.2 | air |  |
| 5 | 340.417 | 6.51 | 1.43387 / 95.1 | element 3 |
| 6 | -340.417 | 11.2 | air |  |
| 7 | 180.401 | 6.35 | 1.43387 / 95.1 | element 4 |
| 8 | 2101.988 | 0.15 | air |  |
| 9 | 134.978 | 10.08 | 1.43387 / 95.1 | element 5 |
| 10 | -464.396 | 0.5 | air |  |
| 11 | 66.474 | 7.69 | 1.59522 / 67.7 | element 6 |
| 12 | 130.178 | 1.02 | air |  |
| 13 | 175.26 | 0.85 | 2.0509 / 26.9 | element 7, asphere |
| 14 | 16.807 | 4.85 | air |  |
| 15 | -27.316 | 0.6 | 1.883 / 40.8 | element 8 |
| 16 | 82.067 | 6 | 1.89286 / 20.4 | element 9 |
| 17 | -13.384 | 0.65 | 2.001 / 29.1 | element 10 |
| 18 | -199.205 | 0.18 | air |  |
| 19 | 79.364 | 2.74 | 1.76182 / 26.5 | element 11 |
| 20 | -82.334 | 71.37 | air |  |
| 21 | -51.897 | 0.9 | 1.95375 / 32.3 | element 12 |
| 22 | 118.334 | 2.81 | 1.92286 / 18.9 | element 13 |
| 23 | -132.642 | 3.24 | air |  |
| 24 | 79.108 | 5.71 | 1.90525 / 35 | element 14 |
| 25 | -106.071 | 0.15 | air | asphere |
| 26 | 66.106 | 1.1 | 1.89286 / 20.4 | element 15 |
| 27 | 30.199 | 7.32 | 1.59522 / 67.7 | element 16 |
| 28 | -311.245 | 4.64 | air |  |
| 29 | infinity | 2.97 | air | stop |
| 30 | -84.23 | 2.45 | 1.80518 / 25.4 | element 17 |
| 31 | -43.498 | 0.9 | 1.7725 / 49.6 | element 18 |
| 32 | -336.92 | 35 | air |  |
| 33 | 98.516 | 3.93 | 1.84666 / 23.8 | element 19 |
| 34 | -107.493 | 3.94 | air |  |
| 35 | 1150.566 | 0.9 | 2.001 / 29.1 | element 20 |
| 36 | 27.79 | 4.29 | 1.497 / 81.5 | element 21 |
| 37 | 340.779 | 0.2 | air |  |
| 38 | 61.773 | 6.28 | 1.48749 / 70.2 | element 22 |
| 39 | -28.037 | 0.9 | 1.883 / 40.8 | element 23 |
| 40 | -87.86 | 0.17 | air |  |
| 41 | 56.631 | 4.81 | 1.48749 / 70.2 | element 24 |
| 42 | -50.104 | 4 | air |  |
| 43 | infinity | 33 | 1.60859 / 46.4 |  |
| 44 | infinity | 13.2 | 1.51633 / 64.1 |  |
| 45 | infinity | 9.39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 13 | -2.00502 | 3.8073E-06 | 1.20614E-08 | -6.29626E-10 | 1.48952E-11 | -1.80263E-13 | 1.01064E-15 | -2.09742E-18 |
| 25 | 2.00037 | 1.55499E-06 | -2.04172E-10 | -4.31101E-13 | 2.12996E-14 | -1.5633E-16 | 4.56206E-19 | -4.80126E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.61 | mm | 0.0384 | printed | lens table of Example 7 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 42.61 | mm | 0.17 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 12, 20, 23, 28 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
