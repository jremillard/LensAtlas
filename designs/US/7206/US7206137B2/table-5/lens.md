# Telephoto lens, 17 elements, 6.01 mm

- lens: US7206137B2/table-5
- source: US7206137B2
- example: Table 5, in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.01
- f_number: not given
- half_field_deg: 9.04
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Konica Minolta Photo Imaging, Inc. from the patent "Taking optical system and
image sensing apparatus". It has 17 elements and 6 aspheric surfaces. The focal length is 6.01 mm,
with a half field of 9.04 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 9.045 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.264 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 35.19 | 0.01 | 1.514 / 42.83 | element 2 |
| 3 | 35.19 | 5.79 | 1.497 / 81.61 | element 3 |
| 4 | -919.485 | 0.1 | air |  |
| 5 | 33.618 | 3.51 | 1.668292 / 58.46 | element 4 |
| 6 | 76.757 | 1 | air |  |
| 7 | 76.34 | 1.1 | 1.8061 / 33.27 | element 5, asphere |
| 8 | 8.868 | 6.77 | air |  |
| 9 | -16.08 | 1 | 1.497 / 81.61 | element 6 |
| 10 | 15.767 | 0.01 | 1.514 / 42.83 | element 7 |
| 11 | 15.767 | 3.24 | 1.84666 / 23.78 | element 8 |
| 12 | 378.217 | 47.42 | air |  |
| 13 | infinity | 1.8 | air | stop |
| 14 | 9.091 | 6.64 | 1.58913 / 61.24 | element 9, asphere |
| 15 | -26.364 | 0.01 | 1.514 / 42.83 | element 10 |
| 16 | -26.364 | 2.4 | 1.834224 / 42.58 | element 11 |
| 17 | 9.829 | 1 | air |  |
| 18 | 9.939 | 2.5 | 1.497 / 81.61 | element 12 |
| 19 | -19.027 | 3.52 | air |  |
| 20 | 76.839 | 2.47 | 1.53048 / 55.72 | element 13, asphere |
| 21 | 22.045 | 3.51 | air | asphere |
| 22 | 33.597 | 2.73 | 1.48749 / 70.45 | element 14 |
| 23 | -13.067 | 0.01 | 1.514 / 42.83 | element 15 |
| 24 | -13.067 | 0.8 | 1.765027 / 26.89 | element 16 |
| 25 | -21.635 | 3.67 | air |  |
| 26 | -17.903 | 1.5 | 1.53048 / 55.72 | element 17, asphere |
| 27 | -26.647 | 1 | air | asphere |
| 28 | infinity | 3.5 | 1.51633 / 64.14 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 2.49041E-05 | 8.13758E-08 | -4.49554E-09 | 0 | -1.67504E-13 |
| 14 | 0 | -6.65843E-05 | 2.51873E-07 | -5.29869E-08 | 1.29513E-09 | -1.31597E-11 |
| 20 | 0 | -1.20828E-03 | -9.85746E-06 | 3.88854E-07 | -1.66592E-08 | 0 |
| 21 | 0 | -1.09887E-03 | 7.22544E-06 | -6.77749E-08 | 0 | 0 |
| 26 | 0 | -3.50821E-04 | -1.50755E-05 | 0 | 0 | 0 |
| 27 | 0 | -6.98374E-04 | -1.05709E-05 | -2.24731E-07 | 1.06287E-08 | 4.53933E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.01 | mm | 0.024 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 12, 21, 25 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
