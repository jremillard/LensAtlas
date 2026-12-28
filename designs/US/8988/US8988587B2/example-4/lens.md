# Zoom lens, 9 elements, 2.42 to 10.7 mm, f/1.24 to 2.33

- lens: US8988587B2/example-4
- source: US8988587B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.42 to 10.7
- f_number: 1.24 to 2.33
- half_field_deg: 79.96 to 16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 9 elements and 2 aspheric surfaces. The focal length is 2.42 to 10.7 mm at f/1.24
to 2.33, with a half field of 79.96 to 16 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d9 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 2.42 | 1.24 | 79.96 | 34.69 | 10.92 | 1.5 | 1.5 |
| 2 | 3.43 | 1.39 | 51.64 | 20.24 | 9.68 | 1.44 | 2.79 |
| 3 | 10.7 | 2.33 | 16 | 3.06 | 1.18 | 1.74 | 10.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.312 | 1.05 | 1.883 / 40.8 | element 1 |
| 2 | 18.318 | 3.99 | air |  |
| 3 | 58.741 | 0.95 | 1.883 / 40.8 | element 2 |
| 4 | 11.944 | 4.18 | air |  |
| 5 | 47.913 | 0.75 | 1.83481 / 42.7 | element 3 |
| 6 | 14.314 | 1.52 | air |  |
| 7 | 15.894 | 2.53 | 1.95906 / 17.5 | element 4 |
| 8 | 33.643 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 17.473 | 2.03 | 1.75501 / 51.2 | element 5, asphere |
| 11 | 106.769 | 0.23 | air | asphere |
| 12 | 12.674 | 3.32 | 1.6779 / 55.3 | element 6 |
| 13 | -43.334 | d13 | air |  |
| 14 | 18.385 | 0.6 | 1.95906 / 17.5 | element 7 |
| 15 | 7.08 | 1.55 | air |  |
| 16 | 23.495 | 1.48 | 1.762 / 40.1 | element 8 |
| 17 | -28.853 | d17 | air |  |
| 18 | -37.926 | 0.68 | 1.77347 / 28.9 | element 9 |
| 19 | -29.531 | 1.23 | air |  |
| 20 | infinity | 2.24 | 1.51633 / 64.1 |  |
| 21 | infinity | 3.66 | air | to the image |

Materials are index / Abbe number.

| surface | K | A5 | A7 | A9 |
|---|---|---|---|---|
| 10 | -11.819 | -2.04456E-05 | -1.09308E-06 | 7.69985E-10 |
| 11 | -1620.44 | -3.17622E-05 | -7.26374E-07 | 3.98578E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.42 | mm | 0.00968 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.37 | mm | 0.0255 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 3.43 | mm | 0.0137 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.37 | mm | 0.0255 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 10.7 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.37 | mm | 0.0255 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
