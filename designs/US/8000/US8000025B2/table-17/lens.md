# Zoom lens, 10 elements, 4.3 to 47.403 mm, f/3.31 to 4.99

- lens: US8000025B2/table-17
- source: US8000025B2
- example: Table 17, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.3 to 47.403
- f_number: 3.31 to 4.99
- half_field_deg: 41.52 to 4.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 10 elements and 4 aspheric surfaces. The focal length is 4.3 to 47.403 mm at f/3.31 to 4.99,
with a half field of 41.52 to 4.27 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.2999 | 3.3104 | 41.525 | 0.305 | 15.6017 | 4.8012 | 3.5048 | 0.871397 |
| 2 | 13.8718 | 4.20958 | 14.5528 | 9.1454 | 5.0041 | 3.7877 | 8.6189 | 0.886372 |
| 3 | 47.4034 | 4.99163 | 4.2738 | 18.3495 | 1.24 | 12.7923 | 2.8954 | 0.870061 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.821 | 0.75 | 1.84666 / 23.8 | element 1 |
| 2 | 19.802 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 19.802 | 2.841 | 1.497 / 81.6 | element 3 |
| 4 | 132.379 | 0.15 | air |  |
| 5 | 19.708 | 2.19 | 1.72916 / 54.7 | element 4 |
| 6 | 63.771 | d6 | air |  |
| 7 | 46.496 | 0.4 | 1.883 / 40.8 | element 5 |
| 8 | 5.159 | 2.99 | air |  |
| 9 | -26.757 | 0.4 | 1.7859 / 43.9 | element 6 |
| 10 | 13.206 | 0.408 | air |  |
| 11 | 10.127 | 1.34 | 1.94595 / 18 | element 7 |
| 12 | 46.546 | d12 | air |  |
| 13 | infinity | 0.3 | air | stop |
| 14 | 4.69 | 2.114 | 1.51835 / 70.3 | element 8, asphere |
| 15 | -14.238 | 1.13 | air | asphere |
| 16 | 6.946 | 0.919 | 1.94595 / 18 | element 9 |
| 17 | 3.99 | d17 | air |  |
| 18 | 11.88 | 1.577 | 1.51835 / 70.3 | element 10, asphere |
| 19 | -613.122 | d19 | air | asphere |
| 20 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 14 | 0 | -6.98798E-04 | -3.07231E-05 | 4.14892E-05 | -7.1936E-06 | 8.33698E-08 | 1.67474E-07 | -1.49651E-08 |
| 15 | 0 | 1.02954E-03 | 2.16803E-04 | -3.21361E-05 | 3.94649E-06 | 2.58926E-07 | -6.31197E-09 | -3.45461E-09 |
| 18 | 0 | -2.31301E-04 | -3.30169E-05 | -5.02139E-06 | 7.52561E-07 | -5.25403E-08 | 2.01872E-09 | -4.40237E-11 |
| 19 | 0 | -5.07083E-04 | 2.66686E-05 | -1.42819E-05 | 1.13449E-06 | -2.14192E-08 | -1.36032E-09 | 4.60748E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.2999 | mm | 0.0172 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.87136 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.525 deg, position 1 | 3.35 | mm | 0.067 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 13.8718 | mm | 0.0555 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.88634 | mm | 0.00694 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 47.4034 | mm | 0.19 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.87037 | mm | 0.0237 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
