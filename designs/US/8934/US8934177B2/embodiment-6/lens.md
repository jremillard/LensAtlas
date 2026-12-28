# Zoom lens, 13 elements, 14.42 to 67.901 mm, f/3.61 to 5.77

- lens: US8934177B2/embodiment-6
- source: US8934177B2
- example: Embodiment 6, TABLE-US-00023 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.42 to 67.901
- f_number: 3.61 to 5.77
- half_field_deg: 39.63 to 8.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Managment Co., Ltd from the patent "Zoom lens system,
interchangeable lens apparatus and camera system". It has 13 elements and 4 aspheric surfaces. The
focal length is 14.42 to 67.901 mm at f/3.61 to 5.77, with a half field of 39.63 to 8.87 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.42 | 3.60557 | 39.6323 | 1.0021 | 29.6067 | 3.1 | 6.7022 | 15.860854 |
| 2 | 31.2903 | 5.15055 | 19.3191 | 8.9196 | 14.2141 | 5.5162 | 11.7609 | 15.86097 |
| 3 | 67.9014 | 5.76932 | 8.8705 | 16.8303 | 2.1493 | 10.2222 | 11.2093 | 15.860288 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.9582 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 22.4962 | 8.7237 | 1.72916 / 54.7 | element 2 |
| 3 | 363.4877 | 0.1742 | 1.5134 / 52.9 | element 3 |
| 4 | 672.0602 | d4 | air | asphere |
| 5 | 309.5152 | 1.15 | 1.91082 / 35.2 | element 4 |
| 6 | 11.7952 | 5.3791 | air |  |
| 7 | -38.8612 | 0.85 | 1.6968 / 55.5 | element 5 |
| 8 | 37.1355 | 0.15 | air |  |
| 9 | 21.5901 | 2.412 | 1.94595 / 18 | element 6 |
| 10 | 74.5386 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 10.0636 | 2.5067 | 1.71736 / 29.5 | element 7 |
| 13 | 11.6522 | 0.15 | air |  |
| 14 | 9.9583 | 0.5 | 1.90366 / 31.3 | element 8 |
| 15 | 6.5525 | 3.5046 | 1.5067 / 70.5 | element 9 |
| 16 | 79.6979 | 2.2332 | air | asphere |
| 17 | 40.3677 | 2.638 | 1.587 / 59.6 | element 10, asphere |
| 18 | -12.5075 | 0.5 | 1.8061 / 33.3 | element 11 |
| 19 | -20.343 | d19 | air |  |
| 20 | 39.9896 | 0.6 | 1.8045 / 39.6 | element 12 |
| 21 | 11.1016 | d21 | air |  |
| 22 | 63.17 | 3.4558 | 1.5067 / 70.5 | element 13 |
| 23 | -58.1445 | d23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 1.411E-06 | 0 |
| 16 | 0 | 1.66788E-04 | 0 |
| 17 | 0 | -2.11534E-05 | -1.76564E-07 |
| 23 | 0 | -3.23969E-05 | -1.60747E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.42 | mm | 0.0577 | printed | TABLE-US-00023 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.86 | mm | 0.0634 | printed | TABLE-US-00023 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.6323 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00023 or the text next to it |
| f_2 | focal length | position 2 | 31.2903 | mm | 0.125 | printed | TABLE-US-00023 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.86 | mm | 0.0634 | printed | TABLE-US-00023 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.3191 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00023 or the text next to it |
| f_3 | focal length | position 3 | 67.9014 | mm | 0.272 | printed | TABLE-US-00023 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.86 | mm | 0.0634 | printed | TABLE-US-00023 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.8705 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
