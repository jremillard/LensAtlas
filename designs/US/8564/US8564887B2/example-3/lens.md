# Zoom lens, 8 elements, 2.7 to 8.06 mm, f/1.1 to 1.81

- lens: US8564887B2/example-3
- source: US8564887B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.7 to 8.06
- f_number: 1.1 to 1.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It has
8 elements and 2 aspheric surfaces. The focal length is 2.7 to 8.06 mm at f/1.1 to 1.81. The table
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

| position | focal length | F-number | d6 | d7 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 2.7 | 1.1 | 34.92 | 7.27 | 3.35 | 2.8 | 1.19486 |
| 2 | 5.35 | 1.45 | 11.61 | 4.23 | 3.03 | 6.16 | 1.18592 |
| 3 | 8.06 | 1.81 | 5.69 | 1.2 | 2.71 | 9.51 | 1.18171 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.808 | 1.5 | 1.88300 / 40.8 | element 1 |
| 2 | 10.784 | 7.07 | air |  |
| 3 | -35.099 | 1.01 | 1.60311 / 60.6 | element 2 |
| 4 | 16.306 | 3.29 | air |  |
| 5 | 25.994 | 2 | 1.94595 / 18.0 | element 3 |
| 6 | 69.028 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 21.089 | 2.88 | 1.69350 / 53.2 | element 4, asphere |
| 9 | -86.231 | 0.23 | air | asphere |
| 10 | 16.497 | 4.38 | 1.49700 / 81.5 | element 5 |
| 11 | -24.264 | 0.4 | air |  |
| 12 | 65.251 | 2.31 | 1.48749 / 70.2 | element 6 |
| 13 | -22.793 | 0.2 | air |  |
| 14 | 17.198 | 0.9 | 1.94595 / 18.0 | element 7 |
| 15 | 7.274 | d15 | air |  |
| 16 | 23.266 | 2.22 | 1.80610 / 40.9 | element 8 |
| 17 | 829.165 | d17 | air |  |
| 18 | infinity | 2 | 1.54400 / 60.0 | prism, filter or cover glass |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -3.50735 | -1.89089E-05 | -1.80705E-08 | -7.12567E-09 | -5.16441E-11 |
| 9 | 0 | 1.05137E-04 | 4.12833E-07 | -8.15268E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.7 | mm | 0.0108 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 5.35 | mm | 0.0214 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 8.06 | mm | 0.0322 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table ends with a glass. A plane surface behind it is added.
- The table prints the angles of view 69.5, 16.1 and 10.6 degrees with an image height of 3.0. The
  first is the half angle. In positions 2 and 3 traced rays reach 3.0 mm at a half angle of 32.2 and
  21.3 degrees, twice the printed ones. So the field is given as image height.
