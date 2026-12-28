# Zoom lens, 11 elements, 18.725 to 52.826 mm, f/3.59 to 5.95

- lens: US11899190B2/example-3
- source: US11899190B2
- example: Example 3, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.725 to 52.826
- f_number: 3.59 to 5.95
- half_field_deg: 49.53 to 21.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, image capture device, and camera system". It has 11 elements and 4 aspheric surfaces. The
focal length is 18.725 to 52.826 mm at f/3.59 to 5.95, with a half field of 49.53 to 21.9 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 18.7252 | 3.59121 | 49.5276 | 0.5 | 21.3171 | 6.1698 | 5.5 |
| 2 | 31.4517 | 4.59215 | 34.4921 | 8.6531 | 8.3279 | 8.8509 | 14.7009 |
| 3 | 52.8261 | 5.94699 | 21.9 | 30.9673 | 2.4958 | 8.5415 | 31.3777 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.7644 | 4.4744 | 1.59283 / 68.6 | element 1 |
| 2 | 1198.1905 | d2 | air |  |
| 3 | 62.4265 | 1.1 | 2.001 / 29.1 | element 2 |
| 4 | 14.3267 | 8.6107 | air |  |
| 5 | -54.9883 | 3.5613 | 1.59283 / 68.6 | element 3 |
| 6 | 17.8691 | 8.6924 | 1.85883 / 30 | element 4 |
| 7 | -178.4818 | 0.1524 | air |  |
| 8 | -177.0796 | 0.8 | 1.834 / 37.3 | element 5 |
| 9 | 696.315 | d9 | air |  |
| 10 | infinity | 1.4 | air | stop |
| 11 | 19.9633 | 3.456 | 1.80998 / 40.9 | element 6, asphere |
| 12 | 56.3623 | 3.1835 | air | asphere |
| 13 | 29.5818 | 3.653 | 1.497 / 81.6 | element 7 |
| 14 | -29.5818 | 2.0803 | air |  |
| 15 | infinity | 0.6 | 1.8061 / 33.3 | element 8 |
| 16 | 10.0729 | 4.7474 | 1.497 / 81.6 | element 9 |
| 17 | -38.6209 | d17 | air |  |
| 18 | -38.7438 | 1.5 | 1.58313 / 59.5 | element 10, asphere |
| 19 | 189.2584 | d19 | air | asphere |
| 20 | -38.9401 | 2.7514 | 2.00272 / 19.3 | element 11 |
| 21 | -30.2676 | 20.0003 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 11 | 0 | 3.18014E-06 | -7.23233E-08 | -5.81701E-10 | 1.23499E-12 | -1.4072E-13 | 0 |
| 12 | 0 | 3.46601E-05 | -3.47479E-08 | -3.40482E-10 | -1.62899E-11 | 0 | 0 |
| 18 | 0 | 8.82062E-05 | 8.52602E-09 | -7.77333E-09 | 4.03562E-11 | 2.41659E-12 | -2.15259E-14 |
| 19 | 0 | 1.0227E-04 | -4.92649E-07 | 3.36192E-09 | -1.03646E-10 | 2.27915E-12 | -1.34418E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.7252 | mm | 0.0749 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 49.5276 deg, position 1 | 19.3 | mm | 0.386 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 20.0675 | mm | 0.0803 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 31.4517 | mm | 0.126 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.0675 | mm | 0.0803 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 52.8261 | mm | 0.211 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 20.0675 | mm | 0.0803 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: back focus.
