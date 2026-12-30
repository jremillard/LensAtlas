# Zoom lens, 14 elements, 4.92 to 104.23 mm, f/2.78 to 5.87

- lens: US7692871B2/example-6
- source: US7692871B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.92 to 104.23
- f_number: 2.78 to 5.87
- half_field_deg: 39.8 to 2.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens device and image pickup apparatus
including the same". It has 14 elements and 2 aspheric surfaces. The focal length is 4.92 to 104.23
mm at f/2.78 to 5.87, with a half field of 39.8 to 2.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.92 | 2.78 | 39.8 | 0.8 | 34.11 | 6.73 | 6.6 | 0.936478 |
| 2 | 31.07 | not given | not given | 28.38 | 4.7 | 11.35 | 16.19 | 0.922614 |
| 3 | 104.23 | 5.87 | 2.15 | 40.09 | 1.77 | 40.77 | 4.13 | 0.928826 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.324 | 1.93 | 1.8061 / 33.3 | element 1 |
| 2 | 36.134 | 6.1 | 1.496999 / 81.5 | element 2 |
| 3 | -1593.867 | 0.1 | air |  |
| 4 | 34.292 | 4.37 | 1.603112 / 60.6 | element 3 |
| 5 | 132.338 | d5 | air |  |
| 6 | 55.422 | 1.02 | 1.882997 / 40.8 | element 4 |
| 7 | 8.94 | 3.73 | air |  |
| 8 | 45.883 | 0.87 | 1.882997 / 40.8 | element 5 |
| 9 | 16.672 | 2.94 | air |  |
| 10 | -57.628 | 0.76 | 1.882997 / 40.8 | element 6 |
| 11 | 45.188 | 0.1 | air |  |
| 12 | 20.109 | 2.37 | 1.92286 / 18.9 | element 7 |
| 13 | -1004.281 | d13 | air |  |
| 14 | infinity | 1.4 | air | stop |
| 15 | 10.269 | 3.41 | 1.743198 / 49.3 | element 8, asphere |
| 16 | 32.248 | 1.48 | air |  |
| 17 | 16.211 | 1.07 | 1.8061 / 33.3 | element 9 |
| 18 | 9.495 | 0.29 | air |  |
| 19 | 15.959 | 0.61 | 2.0033 / 28.3 | element 10 |
| 20 | 7.149 | 2.09 | 1.693501 / 53.2 | element 11 |
| 21 | -107.309 | d21 | air |  |
| 22 | infinity | 0 | air |  |
| 23 | 23.667 | 2.14 | 1.743198 / 49.3 | element 12, asphere |
| 24 | -23.155 | 0.51 | 1.761821 / 26.5 | element 13 |
| 25 | -943.315 | d25 | air |  |
| 26 | 200 | 1.2 | 1.51633 / 64.1 | element 14 |
| 27 | infinity | 1.5 | air |  |
| 28 | infinity | 0.76 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0.0257794 | -5.66906E-05 | -5.3736E-07 | 9.71222E-09 | -4.12277E-10 |
| 23 | -0.528143 | -5.34071E-06 | 8.56601E-07 | -3.33911E-08 | 4.98653E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.92 | mm | 0.0197 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 31.07 | mm | 0.124 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 104.23 | mm | 0.417 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space 21 at the last position is printed as 70.77. 40.77 is used: with it the focal length
  is 104.22 as printed and the image stays in place; with 70.77 the focal length is 350.
