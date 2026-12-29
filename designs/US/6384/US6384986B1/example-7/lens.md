# Zoom lens, 6 elements, 25 to 50 mm, f/4.3 to 8.6

- lens: US6384986B1/example-7
- source: US6384986B1
- example: Example 7, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25 to 50
- f_number: 4.3 to 8.6
- half_field_deg: 34.6 to 19.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 6 elements and 2 aspheric surfaces. The focal length is 25 to 50 mm at f/4.3 to 8.6,
with a half field of 34.6 to 19.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 25 | 4.3 | 34.6 | 5.54 | 7.139667 |
| 2 | 32.3 | not given | not given | 3.36 | 13.774488 |
| 3 | 50 | 8.6 | 19.05 | 0.74 | 29.714838 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.754 | 1.25 | 1.60342 / 38 | element 1 |
| 2 | 16.682 | 1.17 | air |  |
| 3 | -14.364 | 0.85 | 1.84666 / 23.8 | element 2 |
| 4 | -39.502 | 0.85 | air |  |
| 5 | infinity | 1.35 | air | stop |
| 6 | -36.347 | 1.25 | 1.58306 / 30.2 | element 3 |
| 7 | -43.537 | 0.3 | air | asphere |
| 8 | 18.465 | 2.6 | 1.522494 / 59.8 | element 4 |
| 9 | -10.595 | d9 | air |  |
| 10 | -26.582 | 1.85 | 1.58306 / 30.2 | element 5, asphere |
| 11 | -20.283 | 4.37 | air |  |
| 12 | -7.442 | 1.05 | 1.772499 / 49.6 | element 6 |
| 13 | -29.355 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 2.63873E-04 | 4.48995E-06 | -1.29629E-07 | 4.62027E-09 | 0 |
| 10 | 0 | 1.66391E-04 | -3.22654E-06 | 3.50878E-07 | -1.05961E-08 | 1.20214E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25 | mm | 0.1 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 32.3 | mm | 0.129 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 50 | mm | 0.2 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
