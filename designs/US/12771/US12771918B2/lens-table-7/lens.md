# Camera lens, 9 elements, 9 mm

- lens: US12771918B2/lens-table-7
- source: US12771918B2
- example: Example 4 at 25 °C, in text.md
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
- Stop: surface 9.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 60 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.346 | 4.209 | 1.731 / 40.5 | element 1, asphere |
| 2 | 4.861 | 1.746 | air | asphere |
| 3 | -1402.316 | 1.161 | 1.537 / 56 | element 2, asphere |
| 4 | 12.245 | 1.525 | air | asphere |
| 5 | -9.699 | 4.242 | 1.816 / 46.6 | element 3 |
| 6 | -11.228 | 0.4 | air |  |
| 7 | 9.632 | 1.948 | 1.537 / 56 | element 4, asphere |
| 8 | 111.319 | 4.569 | air | asphere |
| 9 | infinity | 0.2 | air | stop |
| 10 | 14.138 | 3.25 | 1.595 / 67.7 | element 5 |
| 11 | -12.512 | 0.2 | air |  |
| 12 | -15.633 | 1.54 | 1.537 / 56 | element 6, asphere |
| 13 | 33.321 | 0.2 | air | asphere |
| 14 | 13.182 | 3.879 | 1.603 / 65.4 | element 7 |
| 15 | -7.598 | 2.779 | 1.762 / 26.5 | element 8 |
| 16 | 30.2 | 1.236 | air |  |
| 17 | 13.783 | 4.5 | 1.589 / 61.2 | element 9, asphere |
| 18 | -116.364 | 1.203 | air | asphere |
| 19 | infinity | 0.58 | 1.517 / 64.2 |  |
| 20 | infinity | 0.15 | air |  |
| 21 | infinity | 0.5 | 1.517 / 64.2 |  |
| 22 | infinity | 0.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -6.31 | 2.28E-04 | -3.5E-05 | 1E-06 | -7.35E-09 | 2.71E-11 |
| 2 | -0.352 | -1.92E-03 | -4.7E-05 | 5E-06 | -2.24E-07 | 4.12E-09 |
| 3 | 0 | 7.71E-04 | -3.3E-05 | 0 | 0 | 0 |
| 4 | 0 | 4.19E-04 | -5E-05 | 0 | 0 | 0 |
| 7 | 0 | -1.49E-04 | 1E-06 | 0 | 0 | 0 |
| 8 | 0 | -4.9E-05 | 3E-06 | 0 | 0 | 0 |
| 12 | 0 | -1.54E-04 | 1E-06 | 0 | 0 | 0 |
| 13 | 0 | 1.84E-04 | 4E-06 | 0 | 0 | 0 |
| 17 | 0 | 6E-06 | 1.2E-05 | -1E-06 | 1.48E-08 | -1.14E-10 |
| 18 | 0 | -3.59E-03 | 1.92E-04 | -6E-06 | 1.06E-07 | -7.51E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.051 | printed | text of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints each lens at 25 °C and at 85 °C. This is the lens at 25 °C.
