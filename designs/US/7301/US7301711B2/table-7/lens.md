# Zoom lens, 16 elements, 16.48 to 48.5 mm

- lens: US7301711B2/table-7
- source: US7301711B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 48.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Fast zoom lens system". It has 16 elements and 4
aspheric surfaces. The focal length is 16.48 to 48.5 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d21 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | not given | not given | 3.1 | 22.66 | 5.1 | 39.007216 |
| 2 | 28 | not given | not given | 18 | 11.18 | 3.21 | 50.927938 |
| 3 | 48.5 | not given | not given | 36.34 | 4.1 | 2 | 65.093625 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 229.819 | 2.4 | 1.84666 / 23.8 | element 1 |
| 2 | 86.758 | 6.2 | 1.713 / 53.9 | element 2 |
| 3 | 490.65 | 0.2 | air |  |
| 4 | 66.686 | 5.19 | 1.7725 / 49.6 | element 3 |
| 5 | 161.314 | d5 | air |  |
| 6 | 61.153 | 0.1 | 1.527 / 43.7 | element 4, asphere |
| 7 | 47.58 | 1.5 | 1.83481 / 42.7 | element 5 |
| 8 | 13.634 | 7.29 | air |  |
| 9 | -53.077 | 1.2 | 1.83481 / 42.7 | element 6 |
| 10 | 36.117 | 0.1 | air |  |
| 11 | 26.693 | 6.15 | 1.64769 / 33.8 | element 7 |
| 12 | -44.082 | 1.49 | air |  |
| 13 | -23.788 | 1.22 | 1.804 / 46.6 | element 8 |
| 14 | 49.598 | 3.68 | 1.84666 / 23.8 | element 9 |
| 15 | -49.598 | d15 | air |  |
| 16 | 48.3 | 4.17 | 1.497 / 81.6 | element 10 |
| 17 | -147.301 | 1.38 | air |  |
| 18 | 34.681 | 6.39 | 1.58636 / 60.9 | element 11 |
| 19 | -88.004 | 4.14 | air | asphere |
| 20 | -23.324 | 1.31 | 1.834 / 37.2 | element 12 |
| 21 | 552.315 | d21 | air |  |
| 22 | 37.316 | 8.47 | 1.497 / 81.6 | element 13 |
| 23 | -37.316 | 0.2 | air |  |
| 24 | 65.008 | 4.86 | 1.48749 / 70.2 | element 14 |
| 25 | -65.008 | 1.2 | 1.80518 / 25.4 | element 15 |
| 26 | -1420.95 | 1.07 | air |  |
| 27 | -1000 | 2.56 | 1.58636 / 60.9 | element 16, asphere |
| 28 | -73.838 | d28 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -1 | 1.4926E-05 | -2.6934E-08 | 4.6606E-11 |
| 19 | -1 | -1.0153E-05 | -2.6627E-08 | 0 |
| 27 | -1 | -1.19E-05 | 1.2828E-08 | -4.1448E-11 |
| 28 | -1 | 1.1025E-05 | 3.3109E-08 | -7.9278E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.01 | mm | 0.156 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.93 | mm | 0.204 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.1 | mm | 0.26 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
