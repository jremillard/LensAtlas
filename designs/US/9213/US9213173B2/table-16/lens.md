# Zoom lens, 14 elements, 92.7 to 174.6 mm, f/4.6

- lens: US9213173B2/table-16
- source: US9213173B2
- example: Table 16, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 92.7 to 174.6
- f_number: 4.6
- half_field_deg: 17.1 to 8.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 14 elements
with spherical surfaces only. The focal length is 92.7 to 174.6 mm at f/4.6, with a half field of
17.1 to 8.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 92.7 | 4.6 | 17.1 | 77.71 | 9.61 | 21.81 | 77.391812 |
| 2 | 125 | 4.6 | 12.6 | 37.8 | 16.46 | 14.95 | 84.271398 |
| 3 | 174.6 | 4.6 | 8.9 | 6.5 | 26.26 | 5.16 | 94.051264 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -193.648 | 2 | 1.57099 / 50.8 | element 1 |
| 2 | 68.408 | 6.07 | air |  |
| 3 | 713.918 | 2 | 1.65412 / 39.7 | element 2 |
| 4 | 111.431 | 0.2 | air |  |
| 5 | 78.286 | 6.15 | 1.80518 / 25.4 | element 3 |
| 6 | 371.084 | d6 | air |  |
| 7 | 129.431 | 2 | 1.8 / 29.9 | element 4 |
| 8 | 52.718 | 8.88 | 1.60311 / 60.7 | element 5 |
| 9 | -185.627 | 3.99 | air |  |
| 10 | 47.652 | 7.5 | 1.618 / 63.4 | element 6 |
| 11 | 134.624 | 10.55 | air |  |
| 12 | 64.505 | 2 | 1.7725 / 49.6 | element 7 |
| 13 | 26.895 | 11.22 | 1.497 / 81.6 | element 8 |
| 14 | 1101.864 | d14 | air |  |
| 15 | -117.571 | 4.11 | 1.80518 / 25.4 | element 9 |
| 16 | -43.018 | 1.8 | 1.60311 / 60.7 | element 10 |
| 17 | 81.085 | 1.27 | air |  |
| 18 | -1247.411 | 1.5 | 1.51633 / 64.1 | element 11 |
| 19 | 68.875 | 2.7 | air |  |
| 20 | infinity | d20 | air | stop |
| 21 | 697.984 | 3.74 | 1.497 / 81.6 | element 12 |
| 22 | -82.282 | 0.1 | air |  |
| 23 | 80.815 | 11.5 | 1.60738 / 56.8 | element 13 |
| 24 | -45.83 | 2 | 1.66998 / 39.3 | element 14 |
| 25 | 177.985 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 92.7 | mm | 0.371 | printed | TABLE-US-00016 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 77.4 | mm | 0.31 | printed | TABLE-US-00016 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 17.1 deg, position 1 | 27.75 | mm | 0.555 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 125 | mm | 0.5 | printed | TABLE-US-00016 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 84.26 | mm | 0.337 | printed | TABLE-US-00016 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.6 deg, position 2 | 27.75 | mm | 0.555 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 174.6 | mm | 0.698 | printed | TABLE-US-00016 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 94.06 | mm | 0.376 | printed | TABLE-US-00016 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.9 deg, position 3 | 27.75 | mm | 0.555 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
