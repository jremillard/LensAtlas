# Zoom lens, 11 elements, 28.86 to 101.51 mm, f/3.57 to 9

- lens: US5691851A/example-17
- source: US5691851A
- example: Example 17, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.86 to 101.51
- f_number: 3.57 to 9
- half_field_deg: 36.85 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements and 2 aspheric
surfaces. The focal length is 28.86 to 101.51 mm at f/3.57 to 9, with a half field of 36.85 to 12.05
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d9 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.86 | 3.57 | 36.85 | 1.1 | 9.38 | 1.94 | 11.23 | 6.992253 |
| 2 | 54.13 | not given | not given | 1.47 | 5.75 | 5.81 | 4.69 | 26.700988 |
| 3 | 101.51 | 9 | 12.05 | 3.38 | 0.8 | 8.87 | 0.79 | 57.205699 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 157.01 | 3 | 1.51633 / 64.2 | element 1 |
| 2 | -53.1 | d2 | air |  |
| 3 | -36.16 | 1.3 | 1.804 / 46.6 | element 2 |
| 4 | 22.09 | 1.47 | air |  |
| 5 | 23.23 | 2.5 | 1.84665 / 23.8 | element 3 |
| 6 | 111.27 | d6 | air |  |
| 7 | 14.89 | 0.9 | 1.84665 / 23.8 | element 4 |
| 8 | 10.8 | 4.1 | 1.49699 / 81.6 | element 5 |
| 9 | -48.02 | d9 | air |  |
| 10 | infinity | 1.3 | air | stop |
| 11 | -23.66 | 3.42 | 1.80518 / 25.4 | element 6, asphere |
| 12 | -49.46 | 0.91 | air |  |
| 13 | -39.81 | 1 | 1.65159 / 58.5 | element 7 |
| 14 | 120.33 | 3.7 | 1.77249 / 49.6 | element 8 |
| 15 | -14.4 | d15 | air | asphere |
| 16 | -25.86 | 2.3 | 1.84665 / 23.8 | element 9 |
| 17 | -19.73 | 0.3 | air |  |
| 18 | -26.17 | 1.3 | 1.69679 / 55.5 | element 10 |
| 19 | -71 | 3.04 | air |  |
| 20 | -18.67 | 1.5 | 1.77249 / 49.6 | element 11 |
| 21 | -1220.31 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 5.04 | -4.96E-05 | -1.08E-07 | -1.67E-09 |
| 15 | -2.77 | -1.1E-04 | 1.43E-07 | 1.38E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.86 | mm | 0.115 | printed | lens table of Example 17 in text.md |
| f_2 | focal length | position 2 | 54.13 | mm | 0.217 | printed | lens table of Example 17 in text.md |
| f_3 | focal length | position 3 | 101.51 | mm | 0.406 | printed | lens table of Example 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
