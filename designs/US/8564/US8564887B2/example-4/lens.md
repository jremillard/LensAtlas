# Zoom lens, 7 elements, 2.9 to 9.35 mm, f/1.25 to 2.21

- lens: US8564887B2/example-4
- source: US8564887B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.9 to 9.35
- f_number: 1.25 to 2.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It has
7 elements and 2 aspheric surfaces. The focal length is 2.9 to 9.35 mm at f/1.25 to 2.21. The table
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
| 1 | 2.9 | 1.25 | 22.2 | 7.92 | 3.35 | 2.9 | 1.98745 |
| 2 | 5.96 | 1.69 | 5.82 | 4.56 | 2.4 | 7.21 | 1.98876 |
| 3 | 9.35 | 2.21 | 2.88 | 1.2 | 1.45 | 11.52 | 1.99511 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.28 | 1.5 | 1.88300 / 40.8 | element 1 |
| 2 | 7.771 | 6.65 | air |  |
| 3 | -19.993 | 0.75 | 1.69680 / 55.5 | element 2 |
| 4 | 23.208 | 1.07 | air |  |
| 5 | 21.875 | 2 | 1.94595 / 18.0 | element 3 |
| 6 | 93.076 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 11.444 | 2.98 | 1.69350 / 53.2 | element 4, asphere |
| 9 | 192.462 | 0.23 | air | asphere |
| 10 | 12.87 | 3.59 | 1.49700 / 81.5 | element 5 |
| 11 | -24.092 | 1.15 | air |  |
| 12 | 18.402 | 0.7 | 1.92286 / 18.9 | element 6 |
| 13 | 6.589 | d13 | air |  |
| 14 | 10.85 | 2.01 | 1.69350 / 53.2 | element 7 |
| 15 | -160.968 | d15 | air |  |
| 16 | infinity | 2 | 1.54400 / 60.0 | prism, filter or cover glass |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | -1.30558 | 5.27322E-05 | 6.81035E-07 | 4.31956E-09 |
| 9 | 0 | 1.64904E-04 | 9.97833E-07 | 7.65853E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.9 | mm | 0.0116 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 5.96 | mm | 0.0238 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 9.35 | mm | 0.0374 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table ends with a glass. A plane surface behind it is added.
- The table prints the angles of view 63.4, 14.5 and 9.1 degrees with an image height of 3.0. The
  first is the half angle. In positions 2 and 3 traced rays reach 3.0 mm at a half angle of 29.2 and
  18.4 degrees, twice the printed ones. So the field is given as image height.
