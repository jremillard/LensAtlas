# Telephoto lens, 25 elements, 820 mm, f/5.9

- lens: US12405453B2/table-1
- source: US12405453B2
- example: Table 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 25
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 820
- f_number: 5.9
- half_field_deg: 1.51
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and imaging apparatus
including the same". It has 25 elements with spherical surfaces only. The focal length is 820 mm at
f/5.9, with a half field of 1.51 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.51 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.563 | 14.23 | 1.59522 / 67.7 | element 1 |
| 2 | 679.967 | 120.54 | air |  |
| 3 | 94.854 | 14.3 | 1.437 / 95.1 | element 2 |
| 4 | -304.998 | 0.17 | air |  |
| 5 | -287.507 | 1.5 | 1.8061 / 33.3 | element 3 |
| 6 | 74.518 | 2.79 | air |  |
| 7 | 74.498 | 11.84 | 1.437 / 95.1 | element 4 |
| 8 | infinity | 17.88 | air |  |
| 9 | 67.13 | 5.78 | 1.89286 / 20.4 | element 5 |
| 10 | 126.373 | 1.51 | air |  |
| 11 | 70.327 | 2 | 1.834 / 37.2 | element 6 |
| 12 | 40.256 | 10.32 | 1.437 / 95.1 | element 7 |
| 13 | 136.385 | 6.96 | air |  |
| 14 | infinity | 5 | air | stop |
| 15 | -565.591 | 1.6 | 1.618 / 63.4 | element 8 |
| 16 | 60.054 | 36.49 | air |  |
| 17 | 100.609 | 1.4 | 1.89286 / 20.4 | element 9 |
| 18 | 65.895 | 7.56 | 1.51742 / 52.4 | element 10 |
| 19 | -93.947 | 1 | air |  |
| 20 | 93.499 | 5.02 | 1.8061 / 33.3 | element 11 |
| 21 | -121.235 | 1.2 | 1.53775 / 74.7 | element 12 |
| 22 | 36.546 | 5.43 | air |  |
| 23 | -82.443 | 1.2 | 1.72916 / 54.7 | element 13 |
| 24 | 68.591 | 3.01 | air |  |
| 25 | 137.981 | 4.68 | 1.65412 / 39.7 | element 14 |
| 26 | -1079.97 | 6.25 | air |  |
| 27 | 71.027 | 10.18 | 1.72047 / 34.7 | element 15 |
| 28 | -58.536 | 1.5 | 1.8081 / 22.8 | element 16 |
| 29 | -358.382 | 2 | air |  |
| 30 | 137.275 | 1.4 | 1.92286 / 20.9 | element 17 |
| 31 | 66.149 | 6.02 | 1.497 / 81.5 | element 18 |
| 32 | -67.277 | 4.78 | air |  |
| 33 | -90.283 | 1.2 | 1.7725 / 49.6 | element 19 |
| 34 | 21.745 | 10.05 | 1.71736 / 29.5 | element 20 |
| 35 | -33.233 | 0.55 | air |  |
| 36 | -25.355 | 1.47 | 1.72916 / 54.7 | element 21 |
| 37 | 33.912 | 9.48 | 1.54072 / 47.2 | element 22 |
| 38 | -22.646 | 0.1 | air |  |
| 39 | -36.033 | 1.2 | 1.6516 / 58.5 | element 23 |
| 40 | 45.606 | 0.1 | air |  |
| 41 | 39.716 | 8.07 | 1.738 / 32.3 | element 24 |
| 42 | -26.727 | 1.2 | 1.92286 / 20.9 | element 25 |
| 43 | -1863.408 | 88.12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 820 | mm | 3.28 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 88.12 | mm | 0.41 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
