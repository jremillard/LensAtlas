# Zoom lens, 6 elements, 39.1 to 75.89 mm, f/4.66 to 9.04

- lens: US5798873A/example-3
- source: US5798873A
- example: Example 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 75.89
- f_number: 4.66 to 9.04
- half_field_deg: 28.95 to 15.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Small-sized zoom lens". It has 6 elements and
one aspheric surface. The focal length is 39.1 to 75.89 mm at f/4.66 to 9.04, with a half field of
28.95 to 15.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 39.1 | 4.66 | 28.95 | 9.22 | 12.019528 |
| 2 | 49.67 | not given | not given | 6.11 | 21.539671 |
| 3 | 75.89 | 9.04 | 15.9 | 2.13 | 45.192068 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.64 | 2 | 1.57098 / 50.8 | element 1 |
| 2 | 83.49 | 0.94 | air |  |
| 3 | -17.28 | 3.25 | 1.834 / 37.2 | element 2 |
| 4 | 21.9 | 0.22 | air |  |
| 5 | 40.22 | 3.72 | 1.51633 / 64.2 | element 3 |
| 6 | -17.12 | 0.15 | air |  |
| 7 | 41.07 | 2.37 | 1.53171 / 48.9 | element 4 |
| 8 | -17.9 | 1.2 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -40.66 | 2 | 1.58306 / 30.2 | element 5, asphere |
| 11 | -29.32 | 5.94 | air |  |
| 12 | -10.16 | 1.1 | 1.69679 / 55.5 | element 6 |
| 13 | -40.83 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 5.734E-05 | 4.279E-07 | 4.256E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 49.67 | mm | 0.199 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 75.89 | mm | 0.304 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
