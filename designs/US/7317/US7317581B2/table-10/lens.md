# Zoom lens, 10 elements, 9.98 to 16.1 mm

- lens: US7317581B2/table-10
- source: US7317581B2
- example: Table 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.98 to 16.1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Fisheye lens system and a fisheye zoom lens
system". It has 10 elements with spherical surfaces only. The focal length is 9.98 to 16.1 mm. The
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
| 1 | 9.98 | not given | not given | 16.27 | 38.772591 |
| 2 | 12 | not given | not given | 10.74 | 43.270827 |
| 3 | 16.1 | not given | not given | 3.79 | 52.388928 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.396 | 1.9 | 1.72916 / 54.7 | element 1 |
| 2 | 21 | 12.12 | air |  |
| 3 | 102.623 | 1.5 | 1.7725 / 49.6 | element 2 |
| 4 | 17.729 | 9.8 | air |  |
| 5 | -832.968 | 1.5 | 1.883 / 40.8 | element 3 |
| 6 | 22.738 | 0.75 | air |  |
| 7 | 21.045 | 10 | 1.71736 / 29.5 | element 4 |
| 8 | -16.717 | 1.5 | 1.883 / 40.8 | element 5 |
| 9 | -96.283 | d9 | air |  |
| 10 | 40.58 | 6.88 | 1.66998 / 39.3 | element 6 |
| 11 | -921.183 | 3 | air |  |
| 12 | 23.503 | 6.12 | 1.497 / 81.6 | element 7 |
| 13 | -14.577 | 2.8 | 1.883 / 40.8 | element 8 |
| 14 | -43.338 | 1 | air |  |
| 15 | 264.137 | 1.5 | 1.80518 / 25.4 | element 9 |
| 16 | 25.756 | 0.75 | air |  |
| 17 | 77.383 | 2.71 | 1.6968 / 55.5 | element 10 |
| 18 | -22.827 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.98 | mm | 0.0399 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.77 | mm | 0.155 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.26 | mm | 0.173 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 16.1 | mm | 0.0644 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 52.39 | mm | 0.21 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
