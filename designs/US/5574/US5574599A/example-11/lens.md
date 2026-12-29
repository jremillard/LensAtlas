# Zoom lens, 11 elements, 21.42 to 29.48 mm, f/3.6 to 4.6

- lens: US5574599A/example-11
- source: US5574599A
- example: Example 11, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 21.42 to 29.48
- f_number: 3.6 to 4.6
- half_field_deg: 45.3 to 36.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and zooming method". It has 11
elements and one aspheric surface. The focal length is 21.42 to 29.48 mm at f/3.6 to 4.6, with a
half field of 45.3 to 36.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 21.42 | 3.6 | 45.3 | 7.07 | 3.4 | 10.978882 |
| 2 | 25.5 | not given | not given | 4.21 | 3.08 | 13.992011 |
| 3 | 29.48 | 4.6 | 36.2 | 2.21 | 2.75 | 17.028965 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 359.46 | 1.39 | 1.834 / 37.2 | element 1 |
| 2 | 14.53 | 3.25 | air |  |
| 3 | 48.81 | 1.26 | 1.6968 / 55.5 | element 2 |
| 4 | 20.87 | 1.89 | air |  |
| 5 | 19.17 | 3.78 | 1.80518 / 25.4 | element 3 |
| 6 | 63.71 | d6 | air |  |
| 7 | 50.13 | 3.4 | 1.51633 / 64.2 | element 4 |
| 8 | -24.69 | 0.25 | air |  |
| 9 | 15.73 | 4.16 | 1.58313 / 59.4 | element 5, asphere |
| 10 | -18.99 | 1.13 | 1.8061 / 41 | element 6 |
| 11 | 70.65 | 1.89 | air |  |
| 12 | infinity | 1.26 | air | stop |
| 13 | 29.68 | 2.27 | 1.51633 / 64.2 | element 7 |
| 14 | -27.29 | 1.26 | 1.80518 / 25.4 | element 8 |
| 15 | 22.3 | 1.01 | air |  |
| 16 | 75.19 | 3.15 | 1.6668 / 33 | element 9 |
| 17 | -18.7 | d17 | air |  |
| 18 | 262.09 | 2.52 | 1.64769 / 33.8 | element 10 |
| 19 | -39.83 | 3.87 | air |  |
| 20 | -10.44 | 1.51 | 1.713 / 53.8 | element 11 |
| 21 | -59.56 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | -3.64E-06 | -3.08E-07 | 9.07E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.42 | mm | 0.0857 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 25.5 | mm | 0.102 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 29.48 | mm | 0.118 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
