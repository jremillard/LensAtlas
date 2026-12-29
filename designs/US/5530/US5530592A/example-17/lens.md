# Zoom lens, 12 elements, 1 to 12.65 mm, f/1.7 to 2.4

- lens: US5530592A/example-17
- source: US5530592A
- example: Example 17, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.65
- f_number: 1.7 to 2.4
- half_field_deg: 32 to 2.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 12
elements and one aspheric surface. The focal length is 1 to 12.65 mm at f/1.7 to 2.4, with a half
field of 32 to 2.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d16 | d21 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.7 | 32 | 0.17 | 6.11 | 2.75 | 0.21 | 0.43902 |
| 2 | 3.98 | not given | not given | 3.65 | 1.88 | 1.71 | 1.99 | 0.446344 |
| 3 | 12.65 | 2.4 | 2.85 | 5.97 | 0.31 | 2.75 | 0.21 | 0.439341 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.532 | 0.312 | 1.84666 / 23.8 | element 1 |
| 2 | 8.061 | 0.091 | air |  |
| 3 | 9.418 | 0.916 | 1.6968 / 55.5 | element 2 |
| 4 | -49.597 | 0.041 | air |  |
| 5 | 6.245 | 0.645 | 1.6968 / 55.5 | element 3 |
| 6 | 31.447 | d6 | air |  |
| 7 | 9.27 | 0.166 | 1.883 / 40.8 | element 4 |
| 8 | 1.615 | 0.713 | air |  |
| 9 | -2.851 | 0.145 | 1.6968 / 55.5 | element 5 |
| 10 | 4.253 | 0.208 | air |  |
| 11 | 4.042 | 0.416 | 1.84666 / 23.8 | element 6 |
| 12 | -15.249 | d12 | air |  |
| 13 | infinity | 0.937 | air | stop |
| 14 | 5.515 | 1 | 1.60342 / 38 | element 7, asphere |
| 15 | -5.139 | 0.187 | 1.883 / 40.8 | element 8 |
| 16 | -70.309 | d16 | air |  |
| 17 | 14.435 | 0.479 | 1.51633 / 64.2 | element 9 |
| 18 | -6.403 | 0.031 | air |  |
| 19 | 6.12 | 0.187 | 1.80518 / 25.4 | element 10 |
| 20 | 2.617 | 0.937 | 1.48749 / 70.2 | element 11 |
| 21 | -6.615 | d21 | air |  |
| 22 | 3.194 | 0.416 | 1.48749 / 70.2 | element 12 |
| 23 | 4.564 | 0.833 | air |  |
| 24 | infinity | 0.52 | 1.51633 / 64.2 |  |
| 25 | infinity | 3.125 | 1.60342 / 38 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -1.049 | -2.648E-03 | 5.36E-04 | -3.779E-04 | 4.93E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 17 in text.md |
| f_2 | focal length | position 2 | 3.98 | mm | 0.0159 | printed | lens table of Example 17 in text.md |
| f_3 | focal length | position 3 | 12.65 | mm | 0.0506 | printed | lens table of Example 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
