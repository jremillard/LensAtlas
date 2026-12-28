# Zoom lens, 18 elements, 14.56 to 211.201 mm, f/3.64 to 5.82

- lens: US9398201B2/embodiment-5
- source: US9398201B2
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.56 to 211.201
- f_number: 3.64 to 5.82
- half_field_deg: 39.82 to 2.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, interchangeable lens apparatus and camera system". It has 18 elements and 3 aspheric
surfaces. The focal length is 14.56 to 211.201 mm at f/3.64 to 5.82, with a half field of 39.82 to
2.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d28 | d30 | d32 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14.5601 | 3.64048 | 39.8202 | 0.45 | 31.076 | 1.6 | 7.169 | 0.45 | 17.784748 |
| 2 | 55.4438 | 4.99258 | 10.6933 | 28.5592 | 7.601 | 6.1696 | 7.3746 | 12.8088 | 17.785748 |
| 3 | 211.2007 | 5.82476 | 2.9049 | 59.7883 | 1 | 1.5951 | 13.8411 | 24.5691 | 17.787979 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.7133 | 1.8 | 1.72825 / 28.3 | element 1 |
| 2 | 60.3694 | 6.3554 | 1.437 / 95.1 | element 2 |
| 3 | -345.3317 | 0.2 | air |  |
| 4 | 62.1027 | 3.8432 | 1.59282 / 68.6 | element 3 |
| 5 | 198.4293 | d5 | air |  |
| 6 | 51.1493 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 14.4405 | 6.5535 | air |  |
| 8 | -32.8964 | 0.7 | 1.8042 / 46.5 | element 5 |
| 9 | 76.0885 | 0.2 | air |  |
| 10 | 33.5834 | 3.2267 | 1.94595 / 18 | element 6 |
| 11 | -61.9735 | 1.3326 | air |  |
| 12 | -23.4006 | 0.7 | 1.90366 / 31.3 | element 7 |
| 13 | -80.2244 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 15.2288 | 1.3798 | 1.92286 / 20.9 | element 8 |
| 16 | 20.9517 | 0.8564 | air |  |
| 17 | 56.7113 | 0.8 | 1.80998 / 40.9 | element 9 |
| 18 | 37.5542 | 0.2 | air | asphere |
| 19 | 18.0838 | 3.361 | 1.48749 / 70.4 | element 10 |
| 20 | -38.7872 | 0.2 | air |  |
| 21 | 42.1823 | 0.6 | 1.80518 / 25.5 | element 11 |
| 22 | 11.1593 | 2.0106 | 1.48749 / 70.4 | element 12 |
| 23 | 19.2332 | 1.7134 | air |  |
| 24 | 22.5914 | 4.0772 | 1.525 / 70.3 | element 13, asphere |
| 25 | -15.1717 | 0.6 | 1.56732 / 42.8 | element 14 |
| 26 | -34.6135 | 1.5961 | air |  |
| 27 | -345.1213 | 1.6609 | 1.51823 / 59 | element 15 |
| 28 | -25.1014 | d28 | air |  |
| 29 | 62.694 | 0.7 | 1.525 / 70.3 | element 16 |
| 30 | 12.4396 | d30 | air | asphere |
| 31 | -14.2685 | 0.7 | 1.59282 / 68.6 | element 17 |
| 32 | -26.4062 | d32 | air |  |
| 33 | -103.2479 | 2.6156 | 1.69895 / 30 | element 18 |
| 34 | -29.1787 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | 5.4642E-05 | 1.05384E-07 | -1.66369E-10 | 1.85982E-12 |
| 24 | 0 | -3.00831E-05 | 0 | 0 | 0 |
| 30 | 0 | -2.19909E-05 | -1.24526E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.5601 | mm | 0.0582 | printed | TABLE-US-00019 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 17.785 | mm | 0.0711 | printed | TABLE-US-00019 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.8202 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 55.4438 | mm | 0.222 | printed | TABLE-US-00019 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.785 | mm | 0.0711 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 211.2007 | mm | 0.845 | printed | TABLE-US-00019 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 17.785 | mm | 0.106 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
