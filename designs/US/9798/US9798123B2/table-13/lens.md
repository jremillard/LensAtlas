# Zoom lens, 16 elements, 28.71 to 102.37 mm, f/3.6 to 5.7

- lens: US9798123B2/table-13
- source: US9798123B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.71 to 102.37
- f_number: 3.6 to 5.7
- half_field_deg: 38.1 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 16 elements
and 3 aspheric surfaces. The focal length is 28.71 to 102.37 mm at f/3.6 to 5.7, with a half field
of 38.1 to 11.6 degrees. The table gives 3 positions.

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
| 1 | 28.71 | 3.6 | 38.1 | 3.03 | 19.868 | 1.5 | 13.303 | 44.256113 |
| 2 | 55.02 | 4.6 | 20.9 | 18.168 | 7.608 | 10.051 | 6.046 | 58.853609 |
| 3 | 102.37 | 5.7 | 11.6 | 41.829 | 1.7 | 15.407 | 1.7 | 75.73596 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 307.486 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 127.344 | 4.64 | 1.59522 / 67.7 | element 2 |
| 3 | -647.263 | 0.1 | air |  |
| 4 | 48.716 | 4.48 | 1.58267 / 46.4 | element 3 |
| 5 | 85.163 | d5 | air |  |
| 6 | 59.227 | 0.31 | 1.52972 / 42.7 | element 4, asphere |
| 7 | 59.227 | 1.1 | 1.91082 / 35.2 | element 5 |
| 8 | 15.884 | 6.81 | air |  |
| 9 | -50.331 | 0.82 | 1.741 / 52.7 | element 6 |
| 10 | 48.199 | 0.48 | air |  |
| 11 | 31.509 | 4.34 | 1.80518 / 25.4 | element 7 |
| 12 | -32.818 | 0.56 | air |  |
| 13 | -24.028 | 0.8 | 1.883 / 40.8 | element 8 |
| 14 | -119.667 | d14 | air |  |
| 15 | infinity | 3.43 | air | stop |
| 16 | 70.625 | 4.83 | 1.6516 / 58.5 | element 9 |
| 17 | -49.323 | 0.1 | air |  |
| 18 | 26.054 | 1 | 1.80518 / 25.4 | element 10 |
| 19 | 15.742 | 5.71 | 1.497 / 81.6 | element 11 |
| 20 | -152.216 | d20 | air |  |
| 21 | -50.16 | 0.8 | 1.72342 / 38 | element 12 |
| 22 | 21.57 | 2.57 | 1.84666 / 23.8 | element 13 |
| 23 | 139.769 | d23 | air |  |
| 24 | 199.617 | 5.31 | 1.61881 / 63.8 | element 14, asphere |
| 25 | -28.724 | 0.1 | air | asphere |
| 26 | -393.053 | 1 | 1.66998 / 39.3 | element 15 |
| 27 | 18.334 | 7.12 | 1.53775 / 74.7 | element 16 |
| 28 | 110.225 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 7.829E-06 | 1.156E-08 | -7.323E-11 | 3.898E-13 |
| 24 | 0 | -8.241E-06 | -2.821E-08 | 5.8E-10 | -4.961E-14 |
| 25 | 0 | 6.429E-06 | -4.179E-09 | 1.621E-10 | 1.427E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.71 | mm | 0.115 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 44.26 | mm | 0.177 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.1 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 55.02 | mm | 0.22 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 58.86 | mm | 0.235 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.9 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 102.37 | mm | 0.409 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 75.76 | mm | 0.303 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.6 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
