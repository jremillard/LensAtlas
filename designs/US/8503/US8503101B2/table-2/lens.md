# Zoom lens, 12 elements, 1.8 to 145.27 mm, f/2.03 to 5.92

- lens: US8503101B2/table-2
- source: US8503101B2
- example: TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.8 to 145.27
- f_number: 2.03 to 5.92
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 12 elements and 3 aspheric surfaces. The focal length is 1.8 to 145.27 mm at
f/2.03 to 5.92. The table gives 3 positions.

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
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d13 | d20 | d23 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 1.8 | 2.03 | 0.67 | 30.66 | 6.6 | 8.14 | 0.99941 |
| 2 | 19.73 | 2.75 | 23.07 | 8.26 | 1.15 | 13.59 | 0.99323 |
| 3 | 145.27 | 5.92 | 28.67 | 2.66 | 12.5 | 2.24 | 0.91812 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.294 | 1 | 1.90366 / 31.3 | element 1 |
| 2 | 23.531 | 6.44 | 1.497 / 81.5 | element 2 |
| 3 | -174.893 | 0.15 | air |  |
| 4 | 21.844 | 3.6 | 1.6516 / 58.5 | element 3 |
| 5 | 77.366 | d5 | air |  |
| 6 | 18.186 | 0.5 | 2.00069 / 25.5 | element 4 |
| 7 | 4.21 | 1.6 | air |  |
| 8 | -9.854 | 0.5 | 1.883 / 40.8 | element 5 |
| 9 | -74.871 | 0.32 | air |  |
| 10 | -19.629 | 0.5 | 1.72916 / 54.7 | element 6 |
| 11 | 6.637 | 0.25 | air |  |
| 12 | 7.742 | 1.3 | 1.92286 / 18.9 | element 7 |
| 13 | -36.129 | d13 | air |  |
| 14 | infinity | 0.15 | air | stop |
| 15 | 18.809 | 2.35 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -9.289 | 1.32 | air | asphere |
| 17 | -7.186 | 0.55 | 1.883 / 40.8 | element 9 |
| 18 | 23.921 | 0.2 | air |  |
| 19 | 18.395 | 2.13 | 1.59282 / 68.6 | element 10 |
| 20 | -8.279 | d20 | air |  |
| 21 | 40.296 | 2.5 | 1.6935 / 53.2 | element 11, asphere |
| 22 | -5.591 | 0.5 | 1.91082 / 35.3 | element 12 |
| 23 | -10.743 | d23 | air |  |
| 24 | infinity | 2.1 | 1.51633 / 64.2 | prism, filter or cover glass |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -1.03304 | 2.99962E-04 | -4.03075E-06 | -7.03057E-08 |
| 16 | 1.20423 | 7.11903E-04 | -3.7259E-06 | 0 |
| 21 | 6.4561 | 4.48579E-06 | 5.906E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.8 | mm | 0.0072 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 19.73 | mm | 0.0789 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 145.27 | mm | 0.581 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table ends with a glass. A plane surface behind it is added.
