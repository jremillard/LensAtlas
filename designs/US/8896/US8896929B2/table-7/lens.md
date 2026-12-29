# Zoom lens, 15 elements, 1 to 1.7 mm, f/1.7 to 2

- lens: US8896929B2/table-7
- source: US8896929B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.7
- f_number: 1.7 to 2
- half_field_deg: 16.2 to 9.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 15 elements with spherical surfaces only. The focal length is 1 to 1.7 mm at
f/1.7 to 2, with a half field of 16.2 to 9.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d16 | d20 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.7 | 16.2 | 0.6835 | 0.0108 | 0.4921 | 0.0391 | 0.0749 | 0.000168 |
| 2 | 1.304 | 1.87 | 12.55 | 0.387 | 0.1457 | 0.408 | 0.1272 | 0.2326 | 0.000164 |
| 3 | 1.7 | 2 | 9.65 | 0.1284 | 0.4334 | 0.3215 | 0.2884 | 0.1286 | 0.000346 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.378 | 0.1308 | 1.801 / 34.97 | element 1 |
| 2 | -14.5055 | 0.2517 | air |  |
| 3 | 7.399 | 0.0407 | 1.48749 / 70.23 | element 2 |
| 4 | 0.8386 | 0.2344 | air |  |
| 5 | -1.8291 | 0.0386 | 1.834 / 37.16 | element 3 |
| 6 | 8.3972 | d6 | air |  |
| 7 | 3.0928 | 0.0404 | 1.80518 / 25.42 | element 4 |
| 8 | 0.988 | 0.2327 | 1.7725 / 49.6 | element 5 |
| 9 | -2.6054 | 0.0043 | air |  |
| 10 | 1.157 | 0.1303 | 1.618 / 63.33 | element 6 |
| 11 | 5.8673 | d11 | air |  |
| 12 | 0.837 | 0.236 | 1.6668 / 33.05 | element 7 |
| 13 | -1.2583 | 0.0322 | 1.65412 / 39.68 | element 8 |
| 14 | 0.5188 | 0.1559 | air |  |
| 15 | -1.0458 | 0.03 | 1.60342 / 38.03 | element 9 |
| 16 | -24.647 | d16 | air |  |
| 17 | 14.0362 | 0.085 | 1.80518 / 25.42 | element 10 |
| 18 | -1.9729 | 0.0517 | air |  |
| 19 | 0.8783 | 0.1813 | 1.497 / 81.61 | element 11 |
| 20 | -11.3473 | d20 | air |  |
| 21 | 1.4794 | 0.0257 | 1.51742 / 52.43 | element 12 |
| 22 | 0.5758 | 0.1867 | air |  |
| 23 | -0.6942 | 0.0291 | 1.7552 / 27.51 | element 13 |
| 24 | 1.2296 | 0.1828 | 1.72916 / 54.68 | element 14 |
| 25 | -0.8469 | d25 | air |  |
| 26 | 1.2047 | 0.118 | 1.7725 / 49.6 | element 15 |
| 27 | -6.8317 | 0.343 | air |  |
| 28 | infinity | 0.6216 | 1.51633 / 64.14 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.753 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 1.304 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 0.753 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 1.7 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 0.753 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
