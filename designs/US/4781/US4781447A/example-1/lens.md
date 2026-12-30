# Zoom lens, 7 elements, 39.1 to 73.7 mm, f/3.6 to 6.8

- lens: US4781447A/example-1
- source: US4781447A
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 73.7
- f_number: 3.6 to 6.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Ultra compact zoom lens". It has 7 elements and
one aspheric surface. The focal length is 39.1 to 73.7 mm at f/3.6 to 6.8. The table gives 3
positions.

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
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 39.1 | 3.6 | not given | 11.736 | 1.809 | 7.464809 |
| 2 | 53.7 | not given | not given | 6.024 | 19.195 | 7.461311 |
| 3 | 73.7 | 6.8 | not given | 1.862 | 43.057 | 7.452828 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.301 | 2.1 | 1.8061 / 40.7 | element 1 |
| 2 | 50.924 | 0.6 | air |  |
| 3 | -44.754 | 0.8 | 1.6 / 42.5 | element 2 |
| 4 | 13.419 | 5.48 | air |  |
| 5 | 40.486 | 0.73 | 1.84666 / 23.8 | element 3 |
| 6 | 17.922 | 2.76 | 1.7725 / 49.6 | element 4 |
| 7 | -25.482 | d7 | air |  |
| 8 | -54.277 | 3.35 | 1.60342 / 38 | element 5 |
| 9 | -17.49 | 2.39 | air |  |
| 10 | -14.803 | 1.33 | 1.7725 / 49.6 | element 6 |
| 11 | 133.466 | d11 | air |  |
| 12 | 221.257 | 8.12 | 1.49154 / 57.8 | element 7, asphere |
| 13 | -45.107 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 12 | -679.3816 | 1.98982E-06 | -1.24704E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 53.7 | mm | 0.215 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 73.7 | mm | 0.295 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls the last aspheric term C12 and prints no B12. It is taken as the power 6: with
  the power 8 it would bend surface 12 by more than 10 mm at its edge.
- Field: the patent prints an image height of 21.6 mm and no angle.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
