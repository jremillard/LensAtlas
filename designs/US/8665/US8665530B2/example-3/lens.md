# Zoom lens, 10 elements, 6.29 to 13.84 mm, f/3.52 to 3.99

- lens: US8665530B2/example-3
- source: US8665530B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.29 to 13.84
- f_number: 3.52 to 3.99
- half_field_deg: 33.33 to 14.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 10 elements and 7 aspheric surfaces. The focal length is 6.29 to 13.84 mm at f/3.52 to
3.99, with a half field of 33.33 to 14.86 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d19 | d21 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.29 | 3.52 | 33.325 | 0.3 | 5.12 | 4.41 | 4.66 | 2.09 | 0.964641 |
| 2 | 10.64 | 4.36 | 19.27 | 2.66 | 2.75 | 2.44 | 4.49 | 4.23 | 0.956135 |
| 3 | 18 | 4.27 | 11.42 | 5.12 | 0.3 | 0.8 | 4.58 | 5.78 | 0.936702 |
| 4 | 8.18 | 3.89 | 25.105 | 1.56 | 3.86 | 3.49 | 4.59 | 3.08 | 0.957175 |
| 5 | 13.84 | 3.99 | 14.855 | 3.75 | 1.67 | 1.4 | 4.49 | 5.28 | 0.92414 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 70.013 | 0.7 | 1.94595 / 17.98 | element 1 |
| 3 | 10.002 | 1.29 | air |  |
| 4 | infinity | 7.3 | 1.84666 / 23.78 |  |
| 5 | infinity | 0.2 | air |  |
| 6 | 12.935 | 1.63 | 1.8061 / 40.88 | element 2, asphere |
| 7 | -17.396 | d7 | air |  |
| 8 | -20.526 | 0.5 | 1.83481 / 42.71 | element 3 |
| 9 | 15.585 | 0.49 | air |  |
| 10 | -28.995 | 0.5 | 1.804 / 46.57 | element 4 |
| 11 | 7.235 | 1.21 | 1.92286 / 18.9 | element 5 |
| 12 | 24.657 | d12 | air |  |
| 13 | 13.935 | 0.9 | 1.53367 / 55.82 | element 6, asphere |
| 14 | infinity | 0.4 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 4.565 | 2.6 | 1.497 / 81.54 | element 7, asphere |
| 17 | -7.576 | 0.72 | air | asphere |
| 18 | 7.336 | 0.7 | 1.92286 / 20.88 | element 8 |
| 19 | 3.75 | d19 | air |  |
| 20 | -20 | 0.6 | 1.63493 / 23.9 | element 9, asphere |
| 21 | 19.57 | d21 | air | asphere |
| 22 | 12.104 | 1.09 | 1.63493 / 23.9 | element 10, asphere |
| 23 | 68.084 | 0 | air |  |
| 24 | infinity | 0.2 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -1.75 | -9.00224E-06 | -7.85006E-07 | -2.3555E-09 |
| 13 | -3.586 | 2.10649E-04 | -3.26039E-05 | 2.19504E-06 |
| 16 | -2.046 | 9.94381E-04 | -5.98107E-06 | -1.31721E-06 |
| 17 | 0.334 | 1.56279E-03 | -1.78961E-05 | -8.58221E-07 |
| 20 | -5 | 5.13699E-04 | -1.42025E-04 | 1.14173E-05 |
| 21 | 5 | 4.00731E-04 | -8.42378E-05 | 1.07902E-05 |
| 22 | 4.901 | -7.22257E-04 | -2.68119E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.29 | mm | 0.0252 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 10.64 | mm | 0.0426 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 18 | mm | 0.072 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 8.18 | mm | 0.0327 | printed | TABLE-US-00003 or the text next to it |
| f_5 | focal length | position 5 | 13.84 | mm | 0.0554 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
