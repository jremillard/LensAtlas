# Zoom lens, 7 elements, 2.85 to 8.27 mm, f/1.24 to 2.03

- lens: US8564887B2/example-1
- source: US8564887B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.85 to 8.27
- f_number: 1.24 to 2.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It has
7 elements and 2 aspheric surfaces. The focal length is 2.85 to 8.27 mm at f/1.24 to 2.03. The table
gives 3 positions.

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
- Field: image heights up to 3.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 2.85 | 1.24 | 18.47 | 8.48 | 3.35 | 4.01 | 1.03376 |
| 2 | 5.56 | 1.63 | 5.21 | 4.84 | 3.34 | 7.66 | 1.03678 |
| 3 | 8.27 | 2.03 | 3.03 | 1.2 | 3.33 | 11.31 | 1.0362 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.612 | 1.05 | 1.88300 / 40.8 | element 1 |
| 2 | 8.065 | 5.62 | air |  |
| 3 | -28.881 | 0.75 | 1.60311 / 60.6 | element 2 |
| 4 | 13.568 | 1.32 | air |  |
| 5 | 15.702 | 2 | 1.92286 / 18.9 | element 3 |
| 6 | 39.527 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 13.032 | 3.09 | 1.69350 / 53.2 | element 4, asphere |
| 9 | -43.33 | 0.23 | air | asphere |
| 10 | 12.047 | 3.87 | 1.48749 / 70.2 | element 5 |
| 11 | -30.488 | 0.15 | air |  |
| 12 | 19.494 | 0.9 | 1.92286 / 18.9 | element 6 |
| 13 | 6.809 | d13 | air |  |
| 14 | 16.944 | 1.76 | 1.69680 / 55.5 | element 7 |
| 15 | -31.298 | d15 | air |  |
| 16 | infinity | 2 | 1.54400 / 60.0 | prism, filter or cover glass |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | -1.7614 | -3.01782E-05 | -7.38647E-08 | -3.1389E-08 |
| 9 | -1.53896 | 7.98255E-05 | -6.35391E-07 | -2.20537E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.85 | mm | 0.0114 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 5.56 | mm | 0.0222 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 8.27 | mm | 0.0331 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table ends with a glass. A plane surface behind it is added.
- The table prints the angles of view 65.0, 15.5 and 10.4 degrees with an image height of 3.0. The
  first is the half angle. In positions 2 and 3 traced rays reach 3.0 mm at a half angle of 31.2 and
  20.9 degrees, twice the printed ones. So the field is given as image height.
