# Zoom lens, 15 elements, 61.5 to 242.51 mm

- lens: US7489452B2/table-2
- source: US7489452B2
- example: Table 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 61.5 to 242.51
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Telephoto zoom lens system". It has 15 elements
with spherical surfaces only. The focal length is 61.5 to 242.51 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 61.5 | not given | not given | 16.23 | 32.04 | 9.13 | 65.497388 |
| 2 | 130 | not given | not given | 49.8 | 17.51 | 3.9 | 83.166256 |
| 3 | 242.51 | not given | not given | 72.38 | 4 | 2.31 | 91.828241 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.463 | 2.5 | 1.80518 / 25.4 | element 1 |
| 2 | 74.83 | 1.94 | air |  |
| 3 | 79.653 | 9.24 | 1.497 / 81.6 | element 2 |
| 4 | -290.868 | 1.15 | air |  |
| 5 | 71.77 | 4.3 | 1.48749 / 70.2 | element 3 |
| 6 | 97.987 | d6 | air |  |
| 7 | -468.378 | 1.8 | 1.7725 / 49.6 | element 4 |
| 8 | 31.082 | 5.32 | air |  |
| 9 | -39.415 | 1.85 | 1.816 / 46.6 | element 5 |
| 10 | 64.085 | 4.36 | 1.84666 / 23.8 | element 6 |
| 11 | -95.104 | 0.54 | air |  |
| 12 | 57.421 | 2.7 | 1.76182 / 26.5 | element 7 |
| 13 | 82.361 | d13 | air |  |
| 14 | 59.706 | 6 | 1.43875 / 95 | element 8 |
| 15 | -107.075 | 0.1 | air |  |
| 16 | 106.112 | 3.4 | 1.72916 / 54.7 | element 9 |
| 17 | -621.079 | 3 | air |  |
| 18 | -50.795 | 2.1 | 1.84666 / 23.8 | element 10 |
| 19 | -120.649 | d19 | air |  |
| 20 | 33.507 | 8.36 | 1.5924 / 68.3 | element 11 |
| 21 | -240.009 | 4.97 | air |  |
| 22 | 324.972 | 2.3 | 1.7432 / 49.3 | element 12 |
| 23 | 31.213 | 3.29 | air |  |
| 24 | 299.989 | 3.63 | 1.60311 / 60.7 | element 13 |
| 25 | -60.867 | 0.3 | air |  |
| 26 | 40.858 | 10.84 | 1.54814 / 45.8 | element 14 |
| 27 | -21.791 | 1.5 | 1.804 / 46.6 | element 15 |
| 28 | 123.329 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 61.5 | mm | 0.246 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 65.54 | mm | 0.262 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 130 | mm | 0.52 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 83.23 | mm | 0.333 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 242.51 | mm | 0.97 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 91.92 | mm | 0.368 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
