# Zoom lens, 8 elements, 5.1 to 49.28 mm, f/3.99 to 6

- lens: US7817347B2/example-9
- source: US7817347B2
- example: Numerical Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 49.28
- f_number: 3.99 to 6
- half_field_deg: 40.43 to 4.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus incorporating
the same". It has 8 elements and 8 aspheric surfaces. The focal length is 5.1 to 49.28 mm at f/3.99
to 6, with a half field of 40.43 to 4.29 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d8 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 3.99 | 40.43 | 0.3 | 14.68 | 5.67 | 5.39 |
| 2 | 14.79 | 5.41 | 13.985 | 8.84 | 5.92 | 9.34 | 8.34 |
| 3 | 49.28 | 6 | 4.295 | 20.09 | 1.47 | 15.46 | 3.48 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.961 | 0.5 | 2.0033 / 28.272 | element 1 |
| 2 | 14.77 | 4 | 1.43875 / 94.93 | element 2 |
| 3 | -53.613 | d3 | air | asphere |
| 4 | -34.831 | 0.8 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 5.706 | 2.4 | air | asphere |
| 6 | -100.668 | 1.6 | 2.0017 / 20.64 | element 4 |
| 7 | -10.639 | 0.6 | 1.7725 / 49.6 | element 5 |
| 8 | -637.39 | d8 | air | asphere |
| 9 | infinity | 0.3 | air | stop |
| 10 | 4.308 | 2.35 | 1.497 / 81.54 | element 6, asphere |
| 11 | -22.956 | 0.1 | air | asphere |
| 12 | 4.628 | 0.7 | 2.11753 / 16.79 | element 7 |
| 13 | 3.321 | d13 | air | asphere |
| 14 | 47.653 | 1.6 | 1.76802 / 49.24 | element 8, asphere |
| 15 | -47.407 | d15 | air |  |
| 16 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.4 | air |  |
| 18 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.35896E-05 | -2.6949E-08 | 0 | 0 |
| 4 | 0 | 1.11996E-03 | -5.27085E-05 | 1.0279E-06 | -8.27781E-09 |
| 5 | 0 | 1.14365E-03 | 3.28026E-05 | -2.56467E-06 | -1.82498E-08 |
| 8 | 0 | -3.36403E-04 | -2.39068E-05 | 4.13921E-07 | -5.00834E-09 |
| 10 | 0 | -8.40786E-04 | -2.45662E-05 | -3.78182E-06 | -7.30622E-08 |
| 11 | 0 | 7.01731E-04 | -6.28115E-05 | 2.56803E-06 | -2.74507E-08 |
| 13 | 0 | 1.25269E-04 | 8.07357E-05 | 0 | 0 |
| 14 | 0.003 | -5.52596E-05 | 4.86922E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.72 | mm | 0.0269 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.43 deg, position 1 | 3.8 | mm | 0.076 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 14.79 | mm | 0.0592 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 9.67 | mm | 0.0387 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 49.28 | mm | 0.197 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.79 | mm | 0.0246 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
