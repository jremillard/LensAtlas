# Zoom lens, 9 elements, 16.22 to 53.51 mm, f/3.6 to 5.8

- lens: US8531768B2/table-19
- source: US8531768B2
- example: Table 19, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.22 to 53.51
- f_number: 3.6 to 5.8
- half_field_deg: 46 to 14.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 9 elements and 6 aspheric
surfaces. The focal length is 16.22 to 53.51 mm at f/3.6 to 5.8, with a half field of 46 to 14.9
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 16.22 | 3.6 | 46 | 24.001 | 4.388 | 10.202 | 3.179734 |
| 2 | 29.74 | 5.2 | 25.4 | 9.96 | 22.117 | 6.266 | 3.17758 |
| 3 | 53.51 | 5.8 | 14.9 | 2.082 | 46.545 | 1 | 3.172124 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 232.866 | 1.2 | 1.8042 / 46.5 | element 1 |
| 2 | 15.783 | 5.522 | air |  |
| 3 | 55.984 | 1.4 | 1.54358 / 55.7 | element 2, asphere |
| 4 | 31.854 | 0.109 | air | asphere |
| 5 | 37.066 | 2.557 | 1.84666 / 23.8 | element 3 |
| 6 | 241.925 | d6 | air |  |
| 7 | infinity | 0.2 | air | stop |
| 8 | 14.361 | 3.458 | 1.6935 / 53.2 | element 4, asphere |
| 9 | -31.575 | 0.1 | air | asphere |
| 10 | 28.472 | 2.793 | 1.48749 / 70.4 | element 5 |
| 11 | -42.946 | 2 | 1.69895 / 30 | element 6 |
| 12 | 11.207 | 2.353 | air |  |
| 13 | -55.437 | 1.614 | 1.6968 / 55.5 | element 7 |
| 14 | -15.296 | 1.164 | air |  |
| 15 | -263.247 | 0.8 | 1.72916 / 54.7 | element 8 |
| 16 | 23.246 | d16 | air |  |
| 17 | -283.576 | 4.922 | 1.54358 / 55.7 | element 9, asphere |
| 18 | -28.643 | d18 | air | asphere |
| 19 | infinity | 2 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.252E-04 | 4.141E-07 | -1.069E-09 |
| 4 | 0 | -1.457E-04 | 4.617E-07 | -1.26E-09 |
| 8 | -1.456 | 2.128E-05 | 7.923E-08 | 0 |
| 9 | 0 | 6.995E-05 | -1.187E-07 | 0 |
| 17 | 0 | 1.646E-06 | -5.232E-08 | 4.156E-11 |
| 18 | 0 | 2.021E-05 | -8.821E-08 | 8.4E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.22 | mm | 0.0649 | printed | TABLE-US-00019 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.181 | mm | 0.0127 | printed | TABLE-US-00019 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.0 deg, position 1 | 14.2 | mm | 0.284 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 29.74 | mm | 0.119 | printed | TABLE-US-00019 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 3.181 | mm | 0.0149 | printed | TABLE-US-00019 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.4 deg, position 2 | 14.2 | mm | 0.284 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 53.51 | mm | 0.214 | printed | TABLE-US-00019 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 3.181 | mm | 0.0268 | printed | TABLE-US-00019 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.9 deg, position 3 | 14.2 | mm | 0.284 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
