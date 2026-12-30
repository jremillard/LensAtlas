# Camera lens, 9 elements, 9 mm

- lens: US12771918B2/lens-table-6
- source: US12771918B2
- example: Example 3 at 25 °C, in text.md
- type: camera lens
- elements: 9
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
and in-vehicle system". It has 9 elements and 10 aspheric surfaces. The focal length is 9 mm, with
a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 60 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.329 | 3.528 | 1.689 / 31 | element 1, asphere |
| 2 | 6.892 | 0.956 | air | asphere |
| 3 | 19.754 | 2.204 | 1.639 / 23.2 | element 2, asphere |
| 4 | 7.769 | 2.107 | air | asphere |
| 5 | -9.319 | 4.461 | 1.788 / 47.4 | element 3 |
| 6 | -9.577 | 4.08 | air |  |
| 7 | infinity | 0.2 | air | stop |
| 8 | 8.656 | 1.411 | 1.537 / 56 | element 4, asphere |
| 9 | -74.186 | 2.078 | air | asphere |
| 10 | 14.931 | 2.2 | 1.528 / 76.5 | element 5 |
| 11 | -9.464 | 0.203 | air |  |
| 12 | -11.375 | 1.296 | 1.537 / 56 | element 6, asphere |
| 13 | 8.543 | 0.553 | air | asphere |
| 14 | 8.439 | 3.758 | 1.595 / 67.7 | element 7 |
| 15 | -6.746 | 1 | 1.762 / 26.5 | element 8 |
| 16 | 11.981 | 0.2 | air |  |
| 17 | 11.562 | 2.978 | 1.693 / 52.9 | element 9, asphere |
| 18 | -89.37 | 1.2 | air | asphere |
| 19 | infinity | 0.58 | 1.517 / 64.2 |  |
| 20 | infinity | 0.15 | air |  |
| 21 | infinity | 0.5 | 1.517 / 64.2 |  |
| 22 | infinity | 0.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -7.28 | 3.01E-04 | -4.2E-05 | 1E-06 | -1.11E-08 | 4.55E-11 |
| 2 | -0.253 | -1.76E-03 | -7E-06 | 1E-06 | -2.97E-08 | 2.52E-10 |
| 3 | 0 | 5.54E-04 | -2.5E-05 | 0 | 0 | 0 |
| 4 | 0 | 8.3E-04 | -4.8E-05 | 0 | 0 | 0 |
| 8 | 0 | -1.8E-04 | 3E-06 | 0 | 0 | 0 |
| 9 | 0 | -1.33E-04 | 7E-06 | 0 | 0 | 0 |
| 12 | 0 | -4.57E-04 | 1E-06 | 0 | 0 | 0 |
| 13 | 0 | 3.03E-04 | 2E-06 | 0 | 0 | 0 |
| 17 | 0 | -1.34E-04 | 3.7E-05 | -2E-06 | 7.62E-08 | -9.25E-10 |
| 18 | 0 | -3.85E-03 | 2.42E-04 | -9E-06 | 2.16E-07 | -2.15E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.051 | printed | text of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Surface 5 is printed as 9.319 at 25 °C, without its minus sign. The table for 85 °C prints
  -9.323, and only the negative radius gives the printed focal length.
- The patent prints each lens at 25 °C and at 85 °C. This is the lens at 25 °C.
