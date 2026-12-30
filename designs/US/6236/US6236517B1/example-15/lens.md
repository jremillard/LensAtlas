# Zoom lens, 12 elements, 28.85 to 101.49 mm, f/3.29 to 9

- lens: US6236517B1/example-15
- source: US6236517B1
- example: Example 15, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.85 to 101.49
- f_number: 3.29 to 9
- half_field_deg: 36.85 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements and 2 aspheric
surfaces. The focal length is 28.85 to 101.49 mm at f/3.29 to 9, with a half field of 36.85 to 12.05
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

| position | focal length | F-number | half field (deg) | d5 | d9 | d15 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 28.85 | 3.29 | 36.85 | 7.3 | 1 | 10.18 | 6.979768 |
| 2 | 54.11 | not given | not given | 4.25 | 5.83 | 4.2 | 25.449975 |
| 3 | 101.49 | 9 | 12.05 | 0.29 | 8.72 | 0.79 | 57.115598 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 163.89 | 3.25 | 1.51633 / 64.2 | element 1 |
| 2 | -26.34 | 1.2 | 1.804 / 46.6 | element 2 |
| 3 | 16.98 | 1.21 | air | asphere |
| 4 | 18.93 | 2.5 | 1.84665 / 23.8 | element 3 |
| 5 | 108.28 | d5 | air |  |
| 6 | 16.38 | 0.9 | 1.84665 / 23.8 | element 4 |
| 7 | 11.85 | 4.6 | 1.48749 / 70.2 | element 5 |
| 8 | -19.38 | 0.9 | 1.84665 / 23.8 | element 6 |
| 9 | -25.91 | d9 | air |  |
| 10 | infinity | 2 | air | stop |
| 11 | -24.61 | 2.07 | 1.80518 / 25.4 | element 7, asphere |
| 12 | -71.21 | 0.48 | air |  |
| 13 | -44.54 | 1.3 | 1.65159 / 58.5 | element 8 |
| 14 | -317.49 | 5 | 1.77249 / 49.6 | element 9 |
| 15 | -13.39 | d15 | air | asphere |
| 16 | -33.6 | 2.3 | 1.84665 / 23.8 | element 10 |
| 17 | -22.01 | 0.77 | air |  |
| 18 | -25.47 | 1.3 | 1.69679 / 55.5 | element 11 |
| 19 | -654.85 | 4.11 | air |  |
| 20 | -18.51 | 1.5 | 1.77249 / 49.6 | element 12 |
| 21 | -202.43 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0.297 | -5.495E-06 | -1.753E-08 | 0 |
| 11 | 5.794 | -7.033E-05 | -5.377E-07 | -8.804E-09 |
| 15 | -2.657 | -1.393E-04 | 1.88E-07 | -2.909E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.85 | mm | 0.115 | printed | lens table of Example 15 in text.md |
| f_2 | focal length | position 2 | 54.11 | mm | 0.216 | printed | lens table of Example 15 in text.md |
| f_3 | focal length | position 3 | 101.49 | mm | 0.406 | printed | lens table of Example 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
