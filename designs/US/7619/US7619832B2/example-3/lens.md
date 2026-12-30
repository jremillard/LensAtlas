# Zoom lens, 9 elements, 4.71 to 17.2 mm, f/3 to 5.7

- lens: US7619832B2/example-3
- source: US7619832B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.71 to 17.2
- f_number: 3 to 5.7
- half_field_deg: 37 to 11.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Imaging apparatus". It has 9 elements and 4
aspheric surfaces. The focal length is 4.71 to 17.2 mm at f/3 to 5.7, with a half field of 37 to
11.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 | d22 |
|---|---|---|---|---|---|---|
| 1 | 4.71 | 3 | 37 | 22.19 | 1.34 | 1.121506 |
| 2 | 12.2 | not given | not given | 4.1 | 7.37 | 1.105111 |
| 3 | 17.2 | 5.7 | 11.65 | 0.8 | 11.39 | 1.082308 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.836 | 4.8 | 1.48749 / 70.2 | element 1 |
| 2 | 624.17 | 0.15 | air |  |
| 3 | 52.758 | 1 | 1.883 / 40.8 | element 2 |
| 4 | 9.454 | 3.99 | air |  |
| 5 | infinity | 10 | 1.7725 / 49.6 |  |
| 6 | infinity | 0.62 | air |  |
| 7 | -116.585 | 0.6 | 1.883 / 40.8 | element 3 |
| 8 | 11.497 | 0.39 | air |  |
| 9 | 11.586 | 2.2 | 1.84666 / 23.9 | element 4 |
| 10 | 96.006 | d10 | air |  |
| 11 | infinity | 0.8 | air | stop |
| 12 | 6.26 | 2 | 1.6935 / 53.2 | element 5, asphere |
| 13 | -29.247 | 0.4 | air | asphere |
| 14 | 6.846 | 1.6 | 1.6935 / 53.2 | element 6 |
| 15 | 38.913 | 0.5 | 1.80518 / 25.4 | element 7 |
| 16 | 3.683 | d16 | air |  |
| 17 | -19.887 | 0.8 | 1.5927 / 35.3 | element 8 |
| 18 | 253.579 | 5.01 | air |  |
| 19 | -144.382 | 2 | 1.73077 / 40.5 | element 9, asphere |
| 20 | -8.877 | 1.5 | air | asphere |
| 21 | infinity | 1.25 | 1.51633 / 64.1 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -2.04787 | 8.93475E-04 | 9.83531E-06 | 1.0924E-06 | 1.30132E-07 |
| 13 | -24.3093 | 4.71249E-04 | 2.02216E-05 | 9.59498E-07 | 2.13765E-07 |
| 19 | -524460 | -1.59761E-03 | -5.35728E-06 | 2.83552E-06 | 8.20922E-08 |
| 20 | -3.79995 | -1.32477E-03 | -1.50934E-05 | 2.37139E-06 | 7.29888E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.71 | mm | 0.0188 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 12.2 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 17.2 | mm | 0.0688 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
