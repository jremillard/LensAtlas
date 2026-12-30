# Camera lens, 10 elements, 9 mm

- lens: US12771918B2/lens-table-9
- source: US12771918B2
- example: Example 5 at 25 °C, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- f_number: not given
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus,
and in-vehicle system". It has 10 elements and 8 aspheric surfaces. The focal length is 9 mm, with
a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 60 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9 | 4.3 | 1.731 / 40.5 | element 1, asphere |
| 2 | 4.333 | 1.261 | air | asphere |
| 3 | 11.915 | 1.878 | 1.762 / 26.5 | element 2 |
| 4 | 8.221 | 1.129 | air |  |
| 5 | 22.228 | 3.127 | 1.639 / 23.2 | element 3, asphere |
| 6 | 18.206 | 0.683 | air | asphere |
| 7 | -54.532 | 4.089 | 1.816 / 46.6 | element 4 |
| 8 | -11.44 | 2.726 | air |  |
| 9 | infinity | 1.8 | air | stop |
| 10 | 10.652 | 2.618 | 1.537 / 56 | element 5, asphere |
| 11 | 17.378 | 1.227 | air | asphere |
| 12 | 14.047 | 1.568 | 1.538 / 74.7 | element 6 |
| 13 | -16.089 | 1.255 | air |  |
| 14 | -9.654 | 2.353 | 1.537 / 56 | element 7, asphere |
| 15 | -20.068 | 0.2 | air | asphere |
| 16 | 10.622 | 3.187 | 1.487 / 70.2 | element 8 |
| 17 | -8.479 | 1 | 1.699 / 30.1 | element 9 |
| 18 | 14.744 | 0.2 | air |  |
| 19 | 8.111 | 4.073 | 1.528 / 76.5 | element 10 |
| 20 | 71.909 | 1.429 | air |  |
| 21 | infinity | 0.58 | 1.517 / 64.2 |  |
| 22 | infinity | 0.15 | air |  |
| 23 | infinity | 0.5 | 1.517 / 64.2 |  |
| 24 | infinity | 0.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -7.15 | 3.82E-04 | -4.2E-05 | 1E-06 | -7.51E-09 | 2.49E-11 |
| 2 | -0.635 | -2.26E-03 | -4.1E-05 | 4E-06 | -1.02E-07 | 1.21E-09 |
| 5 | 0 | -3.83E-04 | 2E-06 | -1.37E-07 | 0 | 0 |
| 6 | 0 | -3.69E-04 | -4E-06 | -1.44E-07 | 0 | 0 |
| 10 | 0 | -1.76E-04 | 1.5E-05 | -3.82E-07 | 0 | 0 |
| 11 | 0 | -4.94E-04 | 3.3E-05 | -1E-06 | 0 | 0 |
| 14 | 0 | -1.15E-03 | 8.2E-05 | -1E-06 | 0 | 0 |
| 15 | 0 | -9.9E-04 | 5E-05 | -1E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.051 | printed | text of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints each lens at 25 °C and at 85 °C. This is the lens at 25 °C.
