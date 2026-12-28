# Zoom lens, 11 elements, 15.45 to 58 mm, f/2.06 to 5

- lens: US10634878B2/data-7
- source: US10634878B2
- example: Numerical Data 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 58
- f_number: 2.06 to 5
- half_field_deg: 38.01 to 13.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 7 aspheric surfaces. The focal length is 15.45 to 58 mm at f/2.06
to 5, with a half field of 38.01 to 13.04 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d10 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.45 | 2.06 | 38.01 | 0.66 | 22.45 | 2.64 | 4.77 | 8.97 |
| 2 | 30.2 | 4 | 23.98 | 4.44 | 8.7 | 1.92 | 19.98 | 6.17 |
| 3 | 58 | 5 | 13.04 | 15.98 | 2.23 | 0.71 | 36.28 | 3.27 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.419 | 1.4 | 1.92286 / 18.9 | element 1 |
| 2 | 41.939 | 3.73 | 1.804 / 46.6 | element 2 |
| 3 | 403.193 | d3 | air |  |
| 4 | 604.628 | 0.85 | 1.883 / 40.8 | element 3 |
| 5 | 17.462 | 6 | air |  |
| 6 | -55.628 | 1 | 1.59349 / 67 | element 4, asphere |
| 7 | 64.027 | 0.3 | air | asphere |
| 8 | 22.083 | 2.28 | 1.95906 / 17.5 | element 5 |
| 9 | 40.471 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 15.881 | 4.78 | 1.804 / 46.6 | element 6, asphere |
| 12 | -102.333 | 0.2 | air | asphere |
| 13 | 22.194 | 2.83 | 1.883 / 40.8 | element 7 |
| 14 | -73.664 | 0.69 | 2.00069 / 25.5 | element 8 |
| 15 | 11.648 | 3 | air |  |
| 16 | infinity | 4 | air |  |
| 17 | 214.709 | 2.43 | 1.804 / 46.6 | element 9 |
| 18 | -18.869 | 4.08 | air |  |
| 19 | -22.518 | 0.7 | 1.57501 / 41.5 | element 10, asphere |
| 20 | 74.572 | d20 | air | asphere |
| 21 | -132.983 | 3.6 | 1.5316 / 55.8 | element 11 |
| 22 | -23.101 | d22 | air | asphere |
| 23 | infinity | 1.33 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 4.73869E-05 | -3.44001E-07 | 1.43598E-09 |
| 7 | 0 | 6.44763E-05 | -4.29196E-07 | 2.01664E-09 |
| 11 | 0 | -2.75727E-05 | 1.79127E-08 | 8.02041E-10 |
| 12 | 0 | 2.28715E-05 | 1.78087E-07 | 0 |
| 19 | 0 | -3.83374E-05 | 1.12279E-06 | 0 |
| 20 | 0 | -3.87533E-05 | 1.07352E-06 | -1.07522E-09 |
| 22 | 0 | 3.98755E-05 | 2.43085E-08 | -2.22202E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.34 | mm | 0.0414 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 30.2 | mm | 0.121 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.55 | mm | 0.0302 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 58 | mm | 0.232 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.64 | mm | 0.029 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
