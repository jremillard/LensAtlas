# Zoom lens, 8 elements, 5.538 to 36.225 mm, f/3.29 to 5.8

- lens: US8325425B2/table-17
- source: US8325425B2
- example: Table 17, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.538 to 36.225
- f_number: 3.29 to 5.8
- half_field_deg: 37.86 to 5.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 4 aspheric surfaces. The focal length is 5.538 to 36.225 mm at f/3.29 to 5.8,
with a half field of 37.86 to 5.99 degrees. The table gives 3 positions.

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
| 1 | 5.5377 | 3.2949 | 37.8649 | 0.5 | 16.2704 | 3.8899 | 4.8791 | 0.511974 |
| 2 | 14.1127 | 3.8442 | 15.3659 | 11.0956 | 5.0362 | 4.839 | 7.0627 | 0.52752 |
| 3 | 36.2248 | 5.79699 | 5.9868 | 19.1926 | 1.45 | 17.2154 | 2.6761 | 0.52445 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.3139 | 0.8 | 1.92286 / 20.9 | element 1 |
| 2 | 18.37307 | 2.9 | 1.7725 / 49.6 | element 2 |
| 3 | 127.0912 | d3 | air |  |
| 4 | -72.33967 | 0.95 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 5.53361 | 1.5088 | air | asphere |
| 6 | 8.10144 | 1.7 | 2.14422 / 17.5 | element 4 |
| 7 | 12.83109 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.58126 | 2.45 | 1.80139 / 45.4 | element 5, asphere |
| 10 | 12.89458 | 0.5 | 1.92286 / 20.9 | element 6 |
| 11 | 4.09435 | 0.48 | air |  |
| 12 | 12.11282 | 1.5 | 1.8042 / 46.5 | element 7 |
| 13 | -29.99816 | d13 | air |  |
| 14 | 16.30826 | 1.7 | 1.8208 / 42.7 | element 8, asphere |
| 15 | -204.4906 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.38654E-04 | -2.03482E-06 | 1.30075E-08 | 0 |
| 5 | -2.38369 | 1.55078E-03 | -1.46113E-05 | 2.67367E-07 | -2.02236E-09 |
| 9 | -0.410236 | 2.0227E-05 | 2.52654E-05 | -7.12069E-06 | 8.11753E-07 |
| 14 | 0 | 5.64788E-05 | 4.75905E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.5377 | mm | 0.0222 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.51202 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.8649 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 14.1127 | mm | 0.0565 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.52769 | mm | 0.00706 | printed | TABLE-US-00017 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.3659 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 36.2248 | mm | 0.145 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.52473 | mm | 0.0181 | printed | TABLE-US-00017 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.9868 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
