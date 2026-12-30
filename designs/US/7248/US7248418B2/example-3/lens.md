# Zoom lens, 9 elements, 5.64 to 16.8 mm, f/2.13 to 5

- lens: US7248418B2/example-3
- source: US7248418B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.64 to 16.8
- f_number: 2.13 to 5
- half_field_deg: 28 to 10.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 9 elements and 4 aspheric surfaces. The focal length is 5.64 to 16.8 mm
at f/2.13 to 5, with a half field of 28 to 10.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d15 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.64 | 2.13 | 28 | 1.5 | 12.31 | 3.17 | 0.7 | 0.602537 |
| 2 | 11.15 | not given | not given | 6.6 | 2.71 | 1.4 | 6.97 | 0.613449 |
| 3 | 16.8 | 5 | 10.1 | 4.01 | 0.8 | 0.88 | 12 | 0.576146 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.248 | 0.8 | 1.696797 / 55.5 | element 1 |
| 2 | 11.139 | 2.5 | air |  |
| 3 | infinity | 10 | 1.696797 / 55.5 |  |
| 4 | infinity | d4 | air |  |
| 5 | -34.597 | 0.7 | 1.603112 / 60.6 | element 2 |
| 6 | 43.046 | 1.4 | 1.805181 / 25.4 | element 3 |
| 7 | -140.373 | d7 | air |  |
| 8 | infinity | 0.7 | air | stop |
| 9 | 5.194 | 2 | 1.48749 / 70.2 | element 4 |
| 10 | -164.837 | 0.25 | air |  |
| 11 | -14.903 | 1.7 | 1.666718 / 48.3 | element 5 |
| 12 | -4.462 | 0.6 | 1.834 / 37.2 | element 6 |
| 13 | -64.758 | 0.2 | air |  |
| 14 | 13.569 | 2 | 1.48749 / 70.2 | element 7, asphere |
| 15 | -5.014 | d15 | air | asphere |
| 16 | 88.288 | 1.2 | 1.49171 / 57.4 | element 8, asphere |
| 17 | 67.332 | 1 | air | asphere |
| 18 | -3.408 | 0.7 | 1.729157 / 54.7 | element 9 |
| 19 | -12.646 | d19 | air |  |
| 20 | infinity | 0.6 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 14.9021 | -3.74979E-03 | -2.23417E-04 | 1.27559E-05 | -3.03564E-06 |
| 15 | 0.294165 | 4.67205E-04 | -1.33565E-04 | 1.28139E-05 | -1.54544E-06 |
| 16 | -4707610 | 6.90793E-03 | -3.09883E-04 | 9.86846E-05 | -1.24701E-06 |
| 17 | -3933610 | 5.4911E-03 | -1.23267E-04 | -1.25373E-06 | 2.4677E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.64 | mm | 0.0226 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 11.15 | mm | 0.0446 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 16.8 | mm | 0.0672 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
