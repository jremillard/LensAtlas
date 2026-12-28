# Zoom lens, 18 elements, 153.5 to 440 mm, f/4.6 to 5.7

- lens: US9645367B2/table-1
- source: US9645367B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 153.5 to 440
- f_number: 4.6 to 5.7
- half_field_deg: 7.9 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 18 elements
with spherical surfaces only. The focal length is 153.5 to 440 mm at f/4.6 to 5.7, with a half field
of 7.9 to 2.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d9 | d17 | d26 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 153.5 | 4.6 | 7.9 | 19.995 | 50.87 | 26.239 | 29.522 | 50.736749 |
| 2 | 260 | 5.1 | 4.7 | 82.586 | 27.22 | 21.425 | 18.749 | 66.323978 |
| 3 | 440 | 5.7 | 2.8 | 133.054 | 3.5 | 8.433 | 1.9 | 96.165225 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 316.957 | 2.966 | 1.7495 / 35.3 | element 1 |
| 2 | 135.722 | 0.45 | air |  |
| 3 | 145.847 | 8.089 | 1.497 / 81.6 | element 2 |
| 4 | 1973.988 | 0.1 | air |  |
| 5 | 159.562 | 8.683 | 1.53775 / 74.7 | element 3 |
| 6 | -1106.779 | d6 | air |  |
| 7 | 93.601 | 4.547 | 1.71736 / 29.5 | element 4 |
| 8 | -594.28 | 1.6 | 1.7859 / 44.2 | element 5 |
| 9 | 57.359 | d9 | air |  |
| 10 | 79.178 | 6.05 | 1.51633 / 64.1 | element 6 |
| 11 | -3090.887 | 1.775 | air |  |
| 12 | -86.7 | 1.45 | 1.8061 / 40.9 | element 7 |
| 13 | 261.975 | 1.75 | air |  |
| 14 | 51.537 | 7.015 | 1.6398 / 34.5 | element 8 |
| 15 | -92.009 | 1.563 | 1.757 / 47.8 | element 9 |
| 16 | 84.591 | 4.7 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 303.474 | 1.703 | 1.71736 / 29.5 | element 10 |
| 19 | 88.857 | 0.7 | air |  |
| 20 | 136.264 | 6.071 | 1.618 / 63.4 | element 11 |
| 21 | -78.404 | 0.885 | air |  |
| 22 | 504.407 | 7.164 | 1.58913 / 61.2 | element 12 |
| 23 | -38.141 | 1.4 | 1.7495 / 35.3 | element 13 |
| 24 | -304.892 | 0.1 | air |  |
| 25 | 85.399 | 6.254 | 1.65844 / 50.9 | element 14 |
| 26 | -209.169 | d26 | air |  |
| 27 | 195.066 | 1.3 | 1.83481 / 42.7 | element 15 |
| 28 | 54.584 | 2.158 | air |  |
| 29 | 1009.436 | 4.614 | 1.71736 / 29.5 | element 16 |
| 30 | -45.585 | 1.684 | 1.497 / 81.6 | element 17 |
| 31 | -122.906 | 14.518 | air |  |
| 32 | -52.996 | 1.3 | 1.804 / 46.6 | element 18 |
| 33 | 445.364 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 153.5 | mm | 0.614 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 50.74 | mm | 0.203 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 7.9 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 260 | mm | 1.04 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 66.32 | mm | 0.265 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.7 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 440 | mm | 1.76 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 96.17 | mm | 0.385 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.8 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
