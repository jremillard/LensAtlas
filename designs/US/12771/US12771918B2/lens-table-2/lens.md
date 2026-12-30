# Camera lens, 6 elements, 9 mm

- lens: US12771918B2/lens-table-2
- source: US12771918B2
- example: Example 1 at 25 °C, in text.md
- type: camera lens
- elements: 6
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
and in-vehicle system". It has 6 elements and 10 aspheric surfaces. The focal length is 9 mm, with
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
| 1 | 9.013 | 4.236 | 1.808 / 40.5 | element 1, asphere |
| 2 | 4.388 | 2.51 | air | asphere |
| 3 | 224.749 | 2.382 | 1.537 / 56 | element 2, asphere |
| 4 | 13.408 | 2.884 | air | asphere |
| 5 | 26.967 | 4.493 | 1.804 / 46.6 | element 3 |
| 6 | -15.477 | 3.874 | air |  |
| 7 | infinity | 3.558 | air | stop |
| 8 | 10.406 | 2.919 | 1.537 / 56 | element 4, asphere |
| 9 | -7.883 | 0.2 | air | asphere |
| 10 | -13.017 | 3.494 | 1.639 / 23.2 | element 5, asphere |
| 11 | 9.28 | 1.301 | air | asphere |
| 12 | 10.046 | 4.489 | 1.589 / 61.2 | element 6, asphere |
| 13 | -19.61 | 3.438 | air | asphere |
| 14 | infinity | 0.58 | 1.517 / 64.2 |  |
| 15 | infinity | 0.15 | air |  |
| 16 | infinity | 0.5 | 1.517 / 64.2 |  |
| 17 | infinity | 0.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -7.978 | 4.561E-04 | -5E-05 | 1E-06 | -1.29E-08 | 5.475E-11 |
| 2 | -0.5371 | -2.778E-03 | -2.1E-05 | 3E-06 | -7.101E-08 | 4.948E-10 |
| 3 | 0 | -6.283E-04 | 6E-06 | 0 | 0 | 0 |
| 4 | 0 | -3.363E-04 | 4E-06 | 0 | 0 | 0 |
| 8 | 0 | 6.3E-05 | 1E-06 | 0 | 0 | 0 |
| 9 | 0 | 6.774E-04 | -1E-06 | 0 | 0 | 0 |
| 10 | 0 | -6.715E-04 | 1E-05 | 0 | 0 | 0 |
| 11 | 0 | -8.695E-04 | 9E-06 | 0 | 0 | 0 |
| 12 | 0 | -2.485E-04 | 4E-06 | -1.885E-07 | 4.251E-09 | 0 |
| 13 | -2.949 | -1.452E-03 | 6.7E-05 | -2E-06 | 2.255E-08 | -6.247E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.051 | printed | text of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints each lens at 25 °C and at 85 °C. This is the lens at 25 °C.
