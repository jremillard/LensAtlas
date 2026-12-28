# Zoom lens, 11 elements, 18.5 to 67.98 mm, f/4.1 to 6.1

- lens: US8908298B2/table-7
- source: US8908298B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 67.98
- f_number: 4.1 to 6.1
- half_field_deg: 38.8 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Zoom lens system and electronic
imaging apparatus using the same". It has 11 elements and 2 aspheric surfaces. The focal length is
18.5 to 67.98 mm at f/4.1 to 6.1, with a half field of 38.8 to 11.6 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d11 | d17 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 4.1 | 38.8 | 2.5 | 25.242 | 10.581 | 39.407974 |
| 2 | 34.99 | 4.9 | 21.8 | 22.814 | 10.177 | 4.746 | 57.404604 |
| 3 | 67.98 | 6.1 | 11.6 | 46.632 | 2 | 2.955 | 79.43495 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.618 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 51.962 | 6.496 | 1.6968 / 55.5 | element 2 |
| 3 | 527.075 | d3 | air |  |
| 4 | 384.913 | 1.3 | 1.7725 / 49.6 | element 3, asphere |
| 5 | 14.5 | 4.648 | air |  |
| 6 | 59.867 | 1.2 | 1.7725 / 49.6 | element 4 |
| 7 | 20.347 | 1.986 | air |  |
| 8 | 21.336 | 4.19 | 1.84666 / 23.8 | element 5 |
| 9 | 182.135 | 4.215 | air |  |
| 10 | -34.291 | 1.1 | 1.7725 / 49.6 | element 6 |
| 11 | -102.839 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 22.972 | 2.825 | 1.48749 / 70.2 | element 7 |
| 14 | -35.076 | 3.799 | air |  |
| 15 | 33.319 | 5 | 1.48749 / 70.2 | element 8 |
| 16 | -15.587 | 1 | 1.845 / 40.9 | element 9 |
| 17 | 135.438 | d17 | air |  |
| 18 | -25.5 | 5.314 | 1.48749 / 70.4 | element 10, asphere |
| 19 | -11.278 | 1.2 | 1.805 / 25.4 | element 11 |
| 20 | -13.128 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 1.691E-05 | -2.846E-08 | 2.941E-11 |
| 18 | 0 | -7.344E-05 | -2.429E-07 | -1.843E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.41 | mm | 0.158 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.8 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 34.99 | mm | 0.14 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.4 | mm | 0.23 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.8 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 67.98 | mm | 0.272 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 79.43 | mm | 0.318 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.6 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
