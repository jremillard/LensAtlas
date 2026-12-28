# Zoom lens, 8 elements, 6.796 to 44.472 mm, f/3.44 to 5.88

- lens: US8325425B2/table-5
- source: US8325425B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.796 to 44.472
- f_number: 3.44 to 5.88
- half_field_deg: 32.06 to 4.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 4 aspheric surfaces. The focal length is 6.796 to 44.472 mm at f/3.44 to 5.88,
with a half field of 32.06 to 4.87 degrees. The table gives 3 positions.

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
| 1 | 6.7963 | 3.43627 | 32.0601 | 0.5 | 17.5535 | 3.9343 | 6.364 | 0.498413 |
| 2 | 17.3331 | 3.88419 | 12.5864 | 11.3199 | 5.304 | 3.8667 | 8.7933 | 0.537544 |
| 3 | 44.472 | 5.87738 | 4.8709 | 18.7857 | 1.45 | 18.8854 | 2.5369 | 0.506329 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.9844 | 0.8 | 2.0017 / 20.6 | element 1 |
| 2 | 17.06934 | 3 | 1.8042 / 46.5 | element 2 |
| 3 | 88.78142 | d3 | air |  |
| 4 | -221.4052 | 1 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 5.56527 | 1.3922 | air | asphere |
| 6 | 8.04492 | 1.7 | 2.0017 / 20.6 | element 4 |
| 7 | 14.3527 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.58023 | 2.5 | 1.77377 / 47.2 | element 5, asphere |
| 10 | 13.17091 | 0.4 | 1.84666 / 23.8 | element 6 |
| 11 | 3.98157 | 0.5 | air |  |
| 12 | 11.32115 | 1.5 | 1.8042 / 46.5 | element 7 |
| 13 | -172.1362 | d13 | air |  |
| 14 | 15.8459 | 1.8 | 1.8042 / 46.5 | element 8, asphere |
| 15 | 696.2075 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -7.92798E-05 | 1.31994E-06 | 0 | 0 |
| 5 | -1.64472 | 8.04967E-04 | -4.09967E-06 | 9.96207E-08 | 3.79729E-09 |
| 9 | -0.385474 | 7.27041E-05 | 1.43854E-05 | -3.37492E-06 | 3.295E-07 |
| 14 | 0 | 4.52987E-05 | 3.58657E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.7963 | mm | 0.0272 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.49855 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.0601 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 17.3331 | mm | 0.0693 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53779 | mm | 0.00867 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.5864 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 44.472 | mm | 0.178 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.50695 | mm | 0.0222 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.8709 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
