# Zoom lens, 13 elements, 92.7 to 174.6 mm, f/4.6

- lens: US9213173B2/table-13
- source: US9213173B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 92.7 to 174.6
- f_number: 4.6
- half_field_deg: 16.9 to 8.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 13 elements
with spherical surfaces only. The focal length is 92.7 to 174.6 mm at f/4.6, with a half field of
16.9 to 8.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 92.7 | 4.6 | 16.9 | 50.79 | 4.75 | 28.47 | 94.19672 |
| 2 | 125 | 4.6 | 12.5 | 26.77 | 14.29 | 18.93 | 103.732274 |
| 3 | 174.6 | 4.6 | 8.9 | 9.43 | 26.99 | 6.23 | 116.438805 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 233.227 | 2 | 1.7725 / 49.6 | element 1 |
| 2 | 55.967 | 9.31 | air |  |
| 3 | -1741.087 | 2 | 1.618 / 63.4 | element 2 |
| 4 | 131.615 | 0.2 | air |  |
| 5 | 69.429 | 5.75 | 1.80518 / 25.4 | element 3 |
| 6 | 150.627 | d6 | air |  |
| 7 | 179.177 | 2 | 1.8 / 29.9 | element 4 |
| 8 | 52.811 | 9.9 | 1.6968 / 55.5 | element 5 |
| 9 | -143.444 | 0.1 | air |  |
| 10 | 48.133 | 7.1 | 1.618 / 63.4 | element 6 |
| 11 | 112.834 | 5.81 | air |  |
| 12 | 45.585 | 2 | 1.65844 / 50.9 | element 7 |
| 13 | 23.718 | 10 | 1.497 / 81.6 | element 8 |
| 14 | 45.752 | d14 | air |  |
| 15 | infinity | 10.05 | air | stop |
| 16 | -87.532 | 5 | 1.8061 / 33.3 | element 9 |
| 17 | -24.997 | 2 | 1.72916 / 54.7 | element 10 |
| 18 | 73.31 | d18 | air |  |
| 19 | -690.221 | 4.78 | 1.497 / 81.6 | element 11 |
| 20 | -67.844 | 0.1 | air |  |
| 21 | 90.741 | 7.96 | 1.618 / 63.4 | element 12 |
| 22 | -38.978 | 1.8 | 1.673 / 38.2 | element 13 |
| 23 | -1261.634 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 92.7 | mm | 0.371 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 94.2 | mm | 0.377 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.9 deg, position 1 | 27.75 | mm | 0.555 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 125 | mm | 0.5 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 103.74 | mm | 0.415 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.5 deg, position 2 | 27.75 | mm | 0.555 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 174.6 | mm | 0.698 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 116.44 | mm | 0.466 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.9 deg, position 3 | 27.75 | mm | 0.555 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
