# Zoom lens, 11 elements, 18.5 to 68 mm

- lens: US7609456B2/table-1
- source: US7609456B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 68
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Standard zoom lens system". It has 11 elements and
2 aspheric surfaces. The focal length is 18.5 to 68 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d14 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | not given | not given | 2.5 | 25.99 | 7.39 | 39.442246 |
| 2 | 35.08 | not given | not given | 21 | 11.5 | 5 | 54.595267 |
| 3 | 68 | not given | not given | 45.46 | 3.5 | 3.73 | 72.102901 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.622 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 50.096 | 7.74 | 1.6968 / 55.5 | element 2 |
| 3 | 378.488 | d3 | air |  |
| 4 | 40.372 | 1.4 | 1.7725 / 49.6 | element 3 |
| 5 | 14.964 | 6.26 | air |  |
| 6 | -193.508 | 1.3 | 1.7725 / 49.6 | element 4 |
| 7 | 16.38 | 2.08 | air |  |
| 8 | 18.223 | 4.87 | 1.84666 / 23.8 | element 5 |
| 9 | 44.373 | d9 | air |  |
| 10 | 39.754 | 1.94 | 1.50581 / 60.6 | element 6 |
| 11 | -58.667 | 0.22 | air |  |
| 12 | 18.643 | 4.69 | 1.48749 / 70.3 | element 7 |
| 13 | -72.867 | 1 | 1.8 / 42.8 | element 8 |
| 14 | 37.232 | d14 | air |  |
| 15 | -50.229 | 2 | 1.52538 / 56.3 | element 9, asphere |
| 16 | -46.57 | 2.58 | air | asphere |
| 17 | -41.07 | 5.93 | 1.62935 / 59 | element 10 |
| 18 | -12.123 | 1.2 | 1.805 / 25.4 | element 11 |
| 19 | -17.369 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | -2.6595E-06 | 0 | 0 |
| 16 | 0 | 4.8429E-05 | 2.8535E-07 | -1.6386E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.44 | mm | 0.158 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 35.08 | mm | 0.14 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54.59 | mm | 0.218 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 72.1 | mm | 0.288 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
