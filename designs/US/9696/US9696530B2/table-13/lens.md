# Zoom lens, 15 elements, 15.3 to 44 mm, f/2.9

- lens: US9696530B2/table-13
- source: US9696530B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.3 to 44
- f_number: 2.9
- half_field_deg: 18.6 to 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 15 elements
with spherical surfaces only. The focal length is 15.3 to 44 mm at f/2.9, with a half field of 18.6
to 6.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d18 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 15.3 | 2.9 | 18.6 | 1.4 | 14.466 | 3.897 | 1.138629 |
| 2 | 28 | 2.9 | 9.9 | 8.705 | 8.257 | 2.801 | 1.138393 |
| 3 | 44 | 2.9 | 6.2 | 11.403 | 1.01 | 7.35 | 1.137547 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.571 | 1 | 1.81392 / 44.7 | element 1 |
| 2 | 18.851 | 2.885 | 1.497 / 81.6 | element 2 |
| 3 | 36.211 | 0.2 | air |  |
| 4 | 24.973 | 3.551 | 1.497 / 81.6 | element 3 |
| 5 | -328.838 | 4 | air |  |
| 6 | 21.818 | 3.386 | 1.497 / 81.6 | element 4 |
| 7 | -373.11 | d7 | air |  |
| 8 | -46.44 | 0.8 | 1.79196 / 44.2 | element 5 |
| 9 | 11.456 | 1.712 | air |  |
| 10 | -25.268 | 0.8 | 1.48749 / 70.2 | element 6 |
| 11 | 12.217 | 1.561 | 1.84666 / 23.8 | element 7 |
| 12 | 73.003 | 0.582 | air |  |
| 13 | -75.747 | 0.75 | 1.72916 / 54.7 | element 8 |
| 14 | -116.222 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 35.766 | 2.511 | 1.65001 / 51.7 | element 9 |
| 17 | -10.279 | 0.75 | 1.80518 / 25.4 | element 10 |
| 18 | -23.665 | d18 | air |  |
| 19 | 29.716 | 1.216 | 1.7725 / 49.6 | element 11 |
| 20 | 84.709 | 0.25 | air |  |
| 21 | 7.939 | 2.85 | 1.497 / 81.6 | element 12 |
| 22 | 1153.092 | 0.75 | 1.65844 / 50.9 | element 13 |
| 23 | 9.397 | 5.956 | air |  |
| 24 | 29.57 | 1.85 | 1.60562 / 43.7 | element 14 |
| 25 | -11.779 | 1.091 | air |  |
| 26 | -7.581 | 0.8 | 1.801 / 35 | element 15 |
| 27 | -30.795 | 8.2 | air |  |
| 28 | infinity | 1.05 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.3 | mm | 0.0612 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.14 | mm | 0.00765 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 18.6 deg, position 1 | 5 | mm | 0.1 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.14 | mm | 0.014 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.9 deg, position 2 | 5 | mm | 0.1 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 44 | mm | 0.176 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.14 | mm | 0.022 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.2 deg, position 3 | 5 | mm | 0.1 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
