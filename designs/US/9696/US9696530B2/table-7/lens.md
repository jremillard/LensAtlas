# Zoom lens, 15 elements, 15.28 to 44 mm, f/2.9

- lens: US9696530B2/table-7
- source: US9696530B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.28 to 44
- f_number: 2.9
- half_field_deg: 18.6 to 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 15 elements
with spherical surfaces only. The focal length is 15.28 to 44 mm at f/2.9, with a half field of 18.6
to 6.3 degrees. The table gives 3 positions.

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
| 1 | 15.28 | 2.9 | 18.6 | 1.4 | 14.337 | 3.709 | 1.109261 |
| 2 | 28 | 2.8 | 9.9 | 8.422 | 8.246 | 2.779 | 1.109637 |
| 3 | 44 | 2.9 | 6.3 | 11.071 | 1.145 | 7.231 | 1.110803 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.19 | 1 | 1.81369 / 42.5 | element 1 |
| 2 | 18.894 | 3.159 | 1.48749 / 70.2 | element 2 |
| 3 | 43.258 | 0.2 | air |  |
| 4 | 24.108 | 3.694 | 1.497 / 81.6 | element 3 |
| 5 | -256.528 | 4 | air |  |
| 6 | 23.152 | 2.894 | 1.497 / 81.6 | element 4 |
| 7 | -10615.414 | d7 | air |  |
| 8 | -49.322 | 0.8 | 1.79942 / 45.1 | element 5 |
| 9 | 11.348 | 1.712 | air |  |
| 10 | -24.186 | 0.8 | 1.48749 / 70.2 | element 6 |
| 11 | 12.18 | 1.561 | 1.84666 / 23.8 | element 7 |
| 12 | 73.129 | 0.582 | air |  |
| 13 | -71.785 | 0.75 | 1.72916 / 54.7 | element 8 |
| 14 | -126.616 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 36.386 | 2.511 | 1.65004 / 51.5 | element 9 |
| 17 | -10.172 | 0.75 | 1.80518 / 25.4 | element 10 |
| 18 | -23.529 | d18 | air |  |
| 19 | 29.464 | 1.216 | 1.7725 / 49.6 | element 11 |
| 20 | 86.359 | 0.25 | air |  |
| 21 | 7.957 | 2.85 | 1.497 / 81.6 | element 12 |
| 22 | -1525.334 | 0.75 | 1.65844 / 50.9 | element 13 |
| 23 | 9.403 | 6.14 | air |  |
| 24 | 28.81 | 1.85 | 1.60562 / 43.7 | element 14 |
| 25 | -11.809 | 1.091 | air |  |
| 26 | -7.616 | 0.8 | 1.801 / 35 | element 15 |
| 27 | -28.853 | 8.2 | air |  |
| 28 | infinity | 1.05 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.28 | mm | 0.0611 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.11 | mm | 0.00764 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 18.6 deg, position 1 | 5 | mm | 0.1 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.11 | mm | 0.014 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.9 deg, position 2 | 5 | mm | 0.1 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 44 | mm | 0.176 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.11 | mm | 0.022 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.3 deg, position 3 | 5.03 | mm | 0.101 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
