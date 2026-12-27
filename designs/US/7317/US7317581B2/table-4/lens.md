# Zoom lens, 10 elements, 10.04 to 16.55 mm

- lens: US7317581B2/table-4
- source: US7317581B2
- example: Table 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.04 to 16.55
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Fisheye lens system and a fisheye zoom lens
system". It has 10 elements with spherical surfaces only. The focal length is 10.04 to 16.55 mm. The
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
| 1 | 10.04 | not given | not given | 19.33 | 38.934518 |
| 2 | 14 | not given | not given | 10.99 | 47.293269 |
| 3 | 16.55 | not given | not given | 7.73 | 52.679429 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.61 | 1.7 | 1.72916 / 54.7 | element 1 |
| 2 | 20.208 | 5.85 | air |  |
| 3 | 33.584 | 1.5 | 1.83481 / 42.7 | element 2 |
| 4 | 15.131 | 8.01 | air |  |
| 5 | -2342.039 | 1.5 | 1.804 / 46.6 | element 3 |
| 6 | 20.269 | 0.46 | air |  |
| 7 | 18.599 | 13.34 | 1.69895 / 30.1 | element 4 |
| 8 | -15 | 1.22 | 1.804 / 46.6 | element 5 |
| 9 | 299.613 | d9 | air |  |
| 10 | 47.277 | 2.45 | 1.66998 / 39.3 | element 6 |
| 11 | -67.303 | 0.1 | air |  |
| 12 | 39.712 | 4.48 | 1.497 / 81.6 | element 7 |
| 13 | -14.12 | 6.54 | 1.883 / 40.8 | element 8 |
| 14 | -37.05 | 1.72 | air |  |
| 15 | -513.777 | 1.5 | 1.80518 / 25.4 | element 9 |
| 16 | 29.601 | 0.6 | air |  |
| 17 | 72.884 | 2.77 | 1.6968 / 55.5 | element 10 |
| 18 | -22.139 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.04 | mm | 0.0402 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.93 | mm | 0.156 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.28 | mm | 0.189 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 16.55 | mm | 0.0662 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 52.66 | mm | 0.211 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
