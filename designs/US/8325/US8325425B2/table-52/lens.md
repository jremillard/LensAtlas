# Zoom lens, 8 elements, 6.799 to 44.457 mm, f/3.53 to 6.03

- lens: US8325425B2/table-52
- source: US8325425B2
- example: Table 52, TABLE-US-00052 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.799 to 44.457
- f_number: 3.53 to 6.03
- half_field_deg: 32.05 to 4.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 4 aspheric surfaces. The focal length is 6.799 to 44.457 mm at f/3.53 to 6.03,
with a half field of 32.05 to 4.87 degrees. The table gives 3 positions.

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
| 1 | 6.7994 | 3.53136 | 32.0505 | 0.5 | 17.4263 | 3.9465 | 6.4503 | 0.499356 |
| 2 | 17.3321 | 4.13883 | 12.5574 | 10.2297 | 5.366 | 4.4359 | 9.24 | 0.53412 |
| 3 | 44.4573 | 6.02867 | 4.8706 | 18.3237 | 1.45 | 18.988 | 2.5357 | 0.503814 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.21902 | 0.8 | 1.92286 / 20.9 | element 1 |
| 2 | 17.02733 | 3 | 1.7725 / 49.6 | element 2 |
| 3 | 141.436 | d3 | air |  |
| 4 | -74.12426 | 1 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 5.93476 | 1.3922 | air | asphere |
| 6 | 8.14754 | 1.7 | 1.94595 / 18 | element 4 |
| 7 | 14.57504 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.6015 | 2.5 | 1.77377 / 47.2 | element 5, asphere |
| 10 | 13.28805 | 0.4 | 1.84666 / 23.8 | element 6 |
| 11 | 4.00087 | 0.5 | air |  |
| 12 | 11.41115 | 1.5 | 1.8042 / 46.5 | element 7 |
| 13 | -89.00278 | d13 | air |  |
| 14 | 14.81798 | 1.8 | 1.58913 / 61.3 | element 8, asphere |
| 15 | -135.3392 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 3.17769E-05 | 2.52415E-07 | 0 | 0 |
| 5 | -2.05246 | 1.03297E-03 | -6.21595E-06 | 1.71504E-07 | 9.00685E-10 |
| 9 | -0.368884 | 4.03259E-05 | 1.87605E-05 | -4.20225E-06 | 3.87468E-07 |
| 14 | 0 | 5.68131E-05 | 5.49828E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.7994 | mm | 0.0272 | printed | TABLE-US-00052 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.49954 | mm | 0.006 | printed | TABLE-US-00052 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.0505 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00052 or the text next to it |
| f_2 | focal length | position 2 | 17.3321 | mm | 0.0693 | printed | TABLE-US-00052 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53445 | mm | 0.00867 | printed | TABLE-US-00052 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.5574 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00052 or the text next to it |
| f_3 | focal length | position 3 | 44.4573 | mm | 0.178 | printed | TABLE-US-00052 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.50459 | mm | 0.0222 | printed | TABLE-US-00052 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.8706 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00052 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
