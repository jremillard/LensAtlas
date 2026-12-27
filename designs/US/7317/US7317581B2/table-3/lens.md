# Zoom lens, 10 elements, 9.99 to 16.1 mm

- lens: US7317581B2/table-3
- source: US7317581B2
- example: Table 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.99 to 16.1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Fisheye lens system and a fisheye zoom lens
system". It has 10 elements with spherical surfaces only. The focal length is 9.99 to 16.1 mm. The
table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d18 |
|---|---|---|---|---|---|
| 1 | 9.99 | not given | not given | 15.36 | 38.970626 |
| 2 | 12 | not given | not given | 10.18 | 43.587471 |
| 3 | 16.1 | not given | not given | 3.62 | 53.009168 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.49 | 1.9 | 1.72916 / 54.7 | element 1 |
| 2 | 20.131 | 11.31 | air |  |
| 3 | 75.438 | 1.5 | 1.7725 / 49.6 | element 2 |
| 4 | 16.614 | 9.11 | air |  |
| 5 | -221.111 | 1.5 | 1.883 / 40.8 | element 3 |
| 6 | 21.73 | 0.7 | air |  |
| 7 | 20.049 | 8.5 | 1.71736 / 29.5 | element 4 |
| 8 | -15.35 | 1.5 | 1.883 / 40.8 | element 5 |
| 9 | -80.922 | d9 | air |  |
| 10 | 38.56 | 2.5 | 1.66998 / 39.3 | element 6 |
| 11 | -408.76 | 0.8 | air |  |
| 12 | 44.7 | 13.03 | 1.497 / 81.6 | element 7 |
| 13 | -11.306 | 2.87 | 1.883 / 40.8 | element 8 |
| 14 | -26.608 | 1.3 | air |  |
| 15 | -134.343 | 1.5 | 1.80518 / 25.4 | element 9 |
| 16 | 33.503 | 0.31 | air |  |
| 17 | 57.904 | 3.05 | 1.6968 / 55.5 | element 10 |
| 18 | -20.5 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.99 | mm | 0.04 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.97 | mm | 0.156 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.58 | mm | 0.174 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 16.1 | mm | 0.0644 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.01 | mm | 0.212 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
