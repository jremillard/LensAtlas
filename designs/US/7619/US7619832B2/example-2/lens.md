# Zoom lens, 8 elements, 4.06 to 15.94 mm, f/3.17 to 6.3

- lens: US7619832B2/example-2
- source: US7619832B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.06 to 15.94
- f_number: 3.17 to 6.3
- half_field_deg: 41.15 to 12.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Imaging apparatus". It has 8 elements and 5
aspheric surfaces. The focal length is 4.06 to 15.94 mm at f/3.17 to 6.3, with a half field of 41.15
to 12.55 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 4.06 | 3.17 | 41.15 | 24.74 | 3.02 | 0.892976 |
| 2 | 11.19 | not given | not given | 4.62 | 10.16 | 0.891768 |
| 3 | 15.94 | 6.3 | 12.55 | 1.21 | 14.91 | 0.889726 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.663 | 1.5 | 1.883 / 40.8 | element 1 |
| 2 | 16.618 | 5.5 | air |  |
| 3 | infinity | 19 | 1.7725 / 49.6 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 85.947 | 1.15 | 1.85961 / 40.3 | element 2, asphere |
| 6 | 8.236 | 1.66 | air |  |
| 7 | 10.88 | 2.5 | 1.84666 / 23.9 | element 3 |
| 8 | 30.932 | d8 | air |  |
| 9 | infinity | 0.5 | air | stop |
| 10 | 6.364 | 2 | 1.6935 / 53.2 | element 4, asphere |
| 11 | -64.751 | 0.97 | air | asphere |
| 12 | 6.317 | 1.6 | 1.6935 / 53.2 | element 5 |
| 13 | 74.67 | 0.5 | 1.80518 / 25.4 | element 6 |
| 14 | 3.606 | d14 | air |  |
| 15 | -10773.414 | 0.8 | 1.5927 / 35.3 | element 7 |
| 16 | 22.665 | 2.01 | air |  |
| 17 | -239.836 | 2 | 1.73077 / 40.5 | element 8, asphere |
| 18 | -8.195 | 1.5 | air | asphere |
| 19 | infinity | 1.25 | 1.51633 / 64.1 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 93.8032 | 4.58085E-05 | 2.19306E-07 | 0 | 0 |
| 10 | -2.05423 | 9.5326E-04 | 2.0588E-05 | 3.08708E-06 | 1.1293E-09 |
| 11 | 30.9419 | 5.23315E-04 | 6.73795E-05 | -1.37951E-07 | 2.14543E-07 |
| 17 | -524721 | -1.34953E-03 | 7.75565E-06 | 2.40415E-06 | 6.8285E-08 |
| 18 | -3.8627 | -1.1549E-03 | -1.03846E-05 | 2.39892E-06 | 6.30842E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.06 | mm | 0.0162 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 11.19 | mm | 0.0448 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 15.94 | mm | 0.0638 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
