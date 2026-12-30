# Zoom lens, 13 elements, 5.2 to 102.24 mm, f/2.87 to 5.83

- lens: US7692871B2/example-2
- source: US7692871B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.2 to 102.24
- f_number: 2.87 to 5.83
- half_field_deg: 37.6 to 2.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens device and image pickup apparatus
including the same". It has 13 elements and 2 aspheric surfaces. The focal length is 5.2 to 102.24
mm at f/2.87 to 5.83, with a half field of 37.6 to 2.15 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.2 | 2.87 | 37.6 | 0.8 | 34.44 | 7.73 | 5.43 | 3.637081 |
| 2 | 37.49 | not given | not given | 31.09 | 4.78 | 11.11 | 15.31 | 3.646883 |
| 3 | 102.24 | 5.83 | 2.15 | 39.49 | 1.88 | 38.63 | 2.46 | 3.635597 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.756 | 1.9 | 1.8061 / 33.3 | element 1 |
| 2 | 35.603 | 5.88 | 1.496999 / 81.5 | element 2 |
| 3 | 6219.853 | 0.1 | air |  |
| 4 | 34.737 | 4.35 | 1.603112 / 60.6 | element 3 |
| 5 | 141.972 | d5 | air |  |
| 6 | 50.161 | 1 | 1.882997 / 40.8 | element 4 |
| 7 | 8.871 | 3.81 | air |  |
| 8 | 63.421 | 0.85 | 1.882997 / 40.8 | element 5 |
| 9 | 16.76 | 2.91 | air |  |
| 10 | -52.934 | 0.75 | 1.882997 / 40.8 | element 6 |
| 11 | 64.163 | 0.1 | air |  |
| 12 | 21.229 | 2.3 | 1.92286 / 18.9 | element 7 |
| 13 | -443.451 | d13 | air |  |
| 14 | infinity | 1.39 | air | stop |
| 15 | 10.252 | 3.18 | 1.743198 / 49.3 | element 8, asphere |
| 16 | 36.275 | 1.82 | air |  |
| 17 | 18.242 | 1.05 | 1.8061 / 33.3 | element 9 |
| 18 | 9.667 | 0.26 | air |  |
| 19 | 14.736 | 0.6 | 2.0033 / 28.3 | element 10 |
| 20 | 6.874 | 2.07 | 1.693501 / 53.2 | element 11 |
| 21 | -116.545 | d21 | air |  |
| 22 | infinity | 0 | air |  |
| 23 | 23.388 | 2.52 | 1.743198 / 49.3 | element 12, asphere |
| 24 | -30.811 | 0.5 | 1.717362 / 29.5 | element 13 |
| 25 | 110.106 | d25 | air |  |
| 26 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0.0440217 | -5.94488E-05 | -5.65696E-07 | 1.25757E-08 | -4.84879E-10 |
| 23 | -0.478176 | -5.01954E-06 | 8.05793E-07 | -3.14984E-08 | 4.85734E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.0208 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 37.49 | mm | 0.15 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 102.24 | mm | 0.409 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Two spaces are misprinted and corrected here: the space 21 at the first position is printed as
  7.23 (7.73 is used), the space 5 at the last position as 38.49 (39.49 is used). With these the
  focal lengths are 5.20 and 102.26 as printed and the image stays in place at 3.64 for all
  positions. As printed they are 5.15 and 93.98, with the image at 3.87 and 6.03.
