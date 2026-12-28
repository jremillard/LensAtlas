# Zoom lens, 16 elements, 28.73 to 103.98 mm, f/3.6 to 5.3

- lens: US9798123B2/table-1
- source: US9798123B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.73 to 103.98
- f_number: 3.6 to 5.3
- half_field_deg: 38.2 to 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 16 elements
and 3 aspheric surfaces. The focal length is 28.73 to 103.98 mm at f/3.6 to 5.3, with a half field
of 38.2 to 11.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d23 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.73 | 3.6 | 38.2 | 2.961 | 17.457 | 1.947 | 8.417 | 48.219627 |
| 2 | 55.09 | 4.4 | 21 | 17.633 | 8.13 | 6.201 | 4.163 | 60.218687 |
| 3 | 103.98 | 5.3 | 11.5 | 31.16 | 1.5 | 8.864 | 1.5 | 73.824256 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 355.144 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 82.785 | 5.75 | 1.816 / 46.6 | element 2 |
| 3 | -912.971 | 0.1 | air |  |
| 4 | 45.198 | 4.91 | 1.72916 / 54.7 | element 3 |
| 5 | 94.377 | d5 | air |  |
| 6 | 127.598 | 0.32 | 1.52972 / 42.7 | element 4, asphere |
| 7 | 127.598 | 1 | 1.883 / 40.8 | element 5 |
| 8 | 15.52 | 5.14 | air |  |
| 9 | -53.138 | 0.82 | 1.816 / 46.6 | element 6 |
| 10 | 37.247 | 1.49 | air |  |
| 11 | 31.356 | 4.96 | 1.72825 / 28.5 | element 7 |
| 12 | -25.086 | 0.36 | air |  |
| 13 | -21.184 | 0.98 | 1.816 / 46.6 | element 8 |
| 14 | -69.048 | d14 | air |  |
| 15 | infinity | 2.38 | air | stop |
| 16 | 31.375 | 3.88 | 1.72916 / 54.7 | element 9 |
| 17 | -331.437 | 0.1 | air |  |
| 18 | 36.614 | 1 | 1.64769 / 33.8 | element 10 |
| 19 | 12.621 | 6.1 | 1.497 / 81.6 | element 11 |
| 20 | -114.657 | d20 | air |  |
| 21 | -42.888 | 0.8 | 1.72916 / 54.7 | element 12 |
| 22 | 24.73 | 2.1 | 1.84666 / 23.8 | element 13 |
| 23 | 125.393 | d23 | air |  |
| 24 | 45.69 | 5.8 | 1.51633 / 64.1 | element 14, asphere |
| 25 | -22.967 | 0.1 | air | asphere |
| 26 | -162.958 | 1 | 1.8061 / 33.3 | element 15 |
| 27 | 16.669 | 6.14 | 1.72916 / 54.7 | element 16 |
| 28 | 123.804 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.139E-05 | -3.323E-09 | -6.156E-11 | 3.902E-13 |
| 24 | 0 | -2.058E-05 | 4.184E-09 | 1.615E-10 | 1.248E-13 |
| 25 | 0 | 1.129E-05 | -8.716E-10 | -7.529E-11 | 1.145E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.73 | mm | 0.115 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 48.22 | mm | 0.193 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.2 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 55.09 | mm | 0.22 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 60.22 | mm | 0.241 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.0 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 103.98 | mm | 0.416 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.82 | mm | 0.295 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.5 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
