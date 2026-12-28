# Zoom lens, 8 elements, 6.457 to 42.241 mm, f/3.43 to 5.93

- lens: US8325425B2/table-61
- source: US8325425B2
- example: Table 61, TABLE-US-00061 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.457 to 42.241
- f_number: 3.43 to 5.93
- half_field_deg: 33.69 to 5.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 4 aspheric surfaces. The focal length is 6.457 to 42.241 mm at f/3.43 to 5.93,
with a half field of 33.69 to 5.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.4574 | 3.43301 | 33.6879 | 0.5 | 16.7547 | 3.9231 | 5.9032 | 0.494507 |
| 2 | 16.4623 | 3.85 | 13.1888 | 11.6929 | 5.2707 | 3.9579 | 8.0996 | 0.541755 |
| 3 | 42.2414 | 5.93349 | 5.1236 | 18.6778 | 1.45 | 18.3061 | 2.6465 | 0.506042 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.63915 | 0.8 | 1.92286 / 20.9 | element 1 |
| 2 | 17.69162 | 2.9 | 1.7725 / 49.6 | element 2 |
| 3 | 141.436 | d3 | air |  |
| 4 | -74.12426 | 0.95 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 5.96172 | 1.3966 | air | asphere |
| 6 | 8.2621 | 1.7 | 2.14422 / 17.5 | element 4 |
| 7 | 12.83109 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.65521 | 2.5009 | 1.80139 / 45.4 | element 5, asphere |
| 10 | 11.21394 | 0.5 | 1.92286 / 20.9 | element 6 |
| 11 | 4.06867 | 0.5 | air |  |
| 12 | 11.22865 | 1.5 | 1.8042 / 46.5 | element 7 |
| 13 | -68.81526 | d13 | air |  |
| 14 | 15.96294 | 1.7 | 1.8061 / 40.7 | element 8, asphere |
| 15 | -270.0127 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 3.83404E-05 | 5.29405E-08 | 1.02032E-09 | 0 |
| 5 | -3.21567 | 1.68391E-03 | -3.0605E-05 | 7.28861E-07 | -5.38787E-09 |
| 9 | -0.345514 | -2.0795E-05 | 2.45075E-05 | -6.29992E-06 | 6.15382E-07 |
| 14 | 0 | 5.07793E-05 | 3.47763E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.4574 | mm | 0.0258 | printed | TABLE-US-00061 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.49458 | mm | 0.006 | printed | TABLE-US-00061 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.6879 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00061 or the text next to it |
| f_2 | focal length | position 2 | 16.4623 | mm | 0.0658 | printed | TABLE-US-00061 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.54184 | mm | 0.00823 | printed | TABLE-US-00061 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.1888 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00061 or the text next to it |
| f_3 | focal length | position 3 | 42.2414 | mm | 0.169 | printed | TABLE-US-00061 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.50628 | mm | 0.0211 | printed | TABLE-US-00061 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.1236 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00061 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
