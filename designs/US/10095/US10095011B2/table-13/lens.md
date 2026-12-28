# Zoom lens, 16 elements, 16.46 to 48.5 mm, f/2.9

- lens: US10095011B2/table-13
- source: US10095011B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.46 to 48.5
- f_number: 2.9
- half_field_deg: 42.1 to 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 16 elements
and 4 aspheric surfaces. The focal length is 16.46 to 48.5 mm at f/2.9, with a half field of 42.1 to
16.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d22 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 16.46 | 2.9 | 42.1 | 2.755 | 19.429 | 5.4 | 37.999194 |
| 2 | 28 | 2.9 | 26.7 | 17.77 | 8.582 | 2.702 | 50.968839 |
| 3 | 48.5 | 2.9 | 16.1 | 36.673 | 2.029 | 1.3 | 66.433411 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 172.901 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 85.927 | 8.527 | 1.72916 / 54.7 | element 2 |
| 3 | 332.762 | 0.2 | air |  |
| 4 | 75.122 | 6.053 | 1.7725 / 49.6 | element 3 |
| 5 | 170.367 | d5 | air |  |
| 6 | 68.489 | 0.1 | 1.52972 / 42.7 | element 4, asphere |
| 7 | 49.432 | 1.3 | 1.883 / 40.8 | element 5 |
| 8 | 14.687 | 9.806 | air |  |
| 9 | -39.496 | 1.1 | 1.83481 / 42.7 | element 6 |
| 10 | 58.716 | 0.33 | air |  |
| 11 | 39.07 | 4.17 | 1.6727 / 32.1 | element 7 |
| 12 | -38.582 | 1.634 | air |  |
| 13 | -22.932 | 1.2 | 1.7725 / 49.6 | element 8 |
| 14 | 55.154 | 3.419 | 1.84666 / 23.8 | element 9 |
| 15 | -58.736 | d15 | air |  |
| 16 | infinity | 1.5 | air | stop |
| 17 | 52.861 | 4.724 | 1.497 / 81.6 | element 10 |
| 18 | -60.398 | 0.508 | air |  |
| 19 | 33.485 | 6.66 | 1.59522 / 67.7 | element 11 |
| 20 | -71.481 | 3.921 | air | asphere |
| 21 | -23.03 | 3.674 | 1.883 / 40.8 | element 12 |
| 22 | 5345.252 | d22 | air |  |
| 23 | 52.622 | 5.675 | 1.497 / 81.6 | element 13 |
| 24 | -33.503 | 0.63 | air |  |
| 25 | -455.993 | 1.2 | 1.80518 / 25.4 | element 14 |
| 26 | 67.707 | 5.581 | 1.497 / 81.6 | element 15 |
| 27 | -58.661 | 0.3 | air |  |
| 28 | -242.539 | 4.793 | 1.51633 / 64.1 | element 16, asphere |
| 29 | -55.47 | d29 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.586E-05 | -3.377E-08 | 6.561E-11 | -3.584E-14 |
| 20 | 0 | -8.292E-06 | -2.695E-08 | -1.339E-11 | 0 |
| 28 | 0 | -2.017E-05 | -3.002E-08 | 1.093E-10 | 0 |
| 29 | 0 | -5.698E-07 | -1.094E-08 | 1.275E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.46 | mm | 0.0658 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38 | mm | 0.152 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.1 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.97 | mm | 0.204 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.7 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 66.44 | mm | 0.266 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 16.1 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
