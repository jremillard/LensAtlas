# Zoom lens, 12 elements, 48.49 to 62.09 mm, f/1.8 to 2.15

- lens: US6285509B1/example-7
- source: US6285509B1
- example: Example 7, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 48.49 to 62.09
- f_number: 1.8 to 2.15
- half_field_deg: 26.1 to 21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and display apparatus having the
same". It has 12 elements and one aspheric surface. The focal length is 48.49 to 62.09 mm at f/1.8
to 2.15, with a half field of 26.1 to 21 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 48.49 | 1.8 | 26.1 | 13.86 | 16.02 | 11.57 | 1.17 | 10.267888 |
| 2 | 54.27 | not given | not given | 7.47 | 19.89 | 9.89 | 5.37 | 10.276396 |
| 3 | 62.09 | 2.15 | 21 | 1.07 | 25.11 | 6.37 | 10.06 | 10.300301 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.048 | 3 | 1.49171 / 57.4 | element 1, asphere |
| 2 | 40.963 | 41.57 | air |  |
| 3 | -58.491 | 2.17 | 1.51633 / 64.1 | element 2 |
| 4 | 73.353 | 3.07 | air |  |
| 5 | 94.672 | 5.11 | 1.80518 / 25.4 | element 3 |
| 6 | -1340.3 | d6 | air |  |
| 7 | 100.727 | 6.47 | 1.6968 / 55.5 | element 4 |
| 8 | -124.59 | 15.7 | air |  |
| 9 | 110.11 | 9.17 | 1.7859 / 44.2 | element 5 |
| 10 | -39.981 | 1.73 | 1.84666 / 23.8 | element 6 |
| 11 | -915.595 | d11 | air |  |
| 12 | -49.791 | 1.73 | 1.51633 / 64.1 | element 7 |
| 13 | 83.476 | d13 | air |  |
| 14 | -358.775 | 2 | 1.60342 / 38 | element 8 |
| 15 | 301.027 | 1.36 | air |  |
| 16 | -587.212 | 9.49 | 1.6968 / 55.5 | element 9 |
| 17 | -37.299 | 2.73 | air |  |
| 18 | -37.211 | 2.6 | 1.80518 / 25.4 | element 10 |
| 19 | -62.204 | 3.64 | air |  |
| 20 | 1732.58 | 5.26 | 1.65844 / 50.9 | element 11 |
| 21 | -135.635 | d21 | air |  |
| 22 | 97.871 | 8.27 | 1.63854 / 55.4 | element 12 |
| 23 | -303.902 | 14 | air |  |
| 24 | infinity | 45 | 1.51633 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.0000337098 | 7.42675E-07 | 1.24597E-10 | -3.82186E-14 | 3.45419E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 48.49 | mm | 0.194 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 54.27 | mm | 0.217 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 62.09 | mm | 0.248 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
