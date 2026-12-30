# Camera lens, 13 elements, 35 mm, f/1.42

- lens: US11536934B2/example-1
- source: US11536934B2
- example: Example 1, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 1.42
- half_field_deg: 31.73
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus having
the same". It has 13 elements and 3 aspheric surfaces. The focal length is 35 mm at f/1.42, with a
half field of 31.73 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.73 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.023 | 1.5 | 1.497 / 81.6 | element 1 |
| 2 | 25.527 | 11.34 | air |  |
| 3 | 127.985 | 1.8 | 1.437 / 95.1 | element 2 |
| 4 | 36.531 | 9.07 | air |  |
| 5 | -98.026 | 2 | 1.80809 / 22.8 | element 3 |
| 6 | 136.852 | 7.01 | 1.88202 / 37.2 | element 4 |
| 7 | -66.13 | 5 | air | asphere |
| 8 | 58.243 | 4.57 | 2.00069 / 25.5 | element 5 |
| 9 | 460.112 | 2 | air |  |
| 10 | 100 | 10 | 1.437 / 95.1 | element 6 |
| 11 | -43.679 | 2 | 1.64769 / 33.8 | element 7 |
| 12 | 29.025 | 4 | air |  |
| 13 | 38.101 | 11.74 | 1.55032 / 75.5 | element 8 |
| 14 | -42.169 | 0 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | 207.159 | 1.5 | 1.437 / 95.1 | element 9 |
| 17 | 28.646 | 10.1 | air |  |
| 18 | 30.139 | 7.17 | 1.72916 / 54.7 | element 10 |
| 19 | -135.982 | 2 | air |  |
| 20 | 74.384 | 2 | 1.90366 / 31.3 | element 11 |
| 21 | 24.687 | 6.21 | 1.497 / 81.6 | element 12 |
| 22 | -500 | 10.48 | air |  |
| 23 | -25.008 | 1.5 | 1.497 / 81.6 | element 13, asphere |
| 24 | -200.217 | 9 | air | asphere |
| 25 | infinity | 1.6 | 1.51633 / 64.1 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 4.07224E-07 | -3.23862E-10 | -1.3738E-12 | 0 |
| 23 | 0 | -4.16203E-05 | 3.02674E-08 | 5.33482E-11 | -9.11642E-13 |
| 24 | 0 | -1.05083E-05 | 5.12526E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 11.06 | mm | 0.0442 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 15, 17, 19 of the patent change with the object distance. The patent
  prints a second value for each of these spaces, but not how far away the object is. The lens is
  given at infinity only.
- For a near object three spaces change: d15 2.00 to 6.14, d17 10.10 to 4.53, d19 2.00 to 3.43. The
  distance of that object is not printed.
