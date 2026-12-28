# Zoom lens, 11 elements, 6 to 24 mm, f/1.53 to 2.28

- lens: US8873155B2/example-4
- source: US8873155B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 24
- f_number: 1.53 to 2.28
- half_field_deg: 38.33 to 10.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 3 aspheric surfaces. The focal length is 6 to 24 mm at f/1.53 to
2.28, with a half field of 38.33 to 10.95 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d10 | d17 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6 | 1.53 | 38.33 | 0.3 | 17.96 | 3.05 | 3.51 | 5 |
| 2 | 12.1 | 2 | 21.59 | 5.64 | 6.58 | 1.18 | 4.82 | 7.71 |
| 3 | 24 | 2.28 | 10.95 | 14.48 | 1.9 | 1.43 | 10.82 | 6.88 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.13 | 1 | 1.95906 / 17.5 | element 1 |
| 2 | 19.602 | 5.1 | 1.816 / 46.6 | element 2 |
| 3 | 79.701 | d3 | air |  |
| 4 | 38.809 | 0.8 | 1.95874 / 32.3 | element 3 |
| 5 | 8.91 | 5.16 | air |  |
| 6 | -41.275 | 0.6 | 1.6516 / 58.5 | element 4 |
| 7 | 16.248 | 1.35 | air |  |
| 8 | 17.094 | 1.96 | 1.95906 / 17.5 | element 5 |
| 9 | 51.725 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 10.012 | 3.64 | 1.8208 / 42.7 | element 6, asphere |
| 12 | -35.342 | 0.2 | air | asphere |
| 13 | 21.915 | 2.19 | 1.59522 / 67.7 | element 7, asphere |
| 14 | -23.835 | 0.6 | 1.84666 / 23.9 | element 8 |
| 15 | 8.669 | 2.14 | air |  |
| 16 | -11.751 | 1.42 | 1.497 / 81.5 | element 9 |
| 17 | -7.718 | d17 | air |  |
| 18 | 15.011 | 2.63 | 1.91082 / 35.3 | element 10 |
| 19 | -89.579 | 0.6 | 1.95906 / 17.5 | element 11 |
| 20 | 39.342 | d20 | air |  |
| 21 | infinity | 1.1 | 1.51633 / 64.1 |  |
| 22 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 11 | 0.678386 | -1.00803E-04 | -2.30352E-06 | 6.98164E-08 | -2.44475E-09 | 2.26698E-11 |
| 12 | 0 | 6.50217E-05 | 9.59061E-07 | 2.19062E-08 | -2.68783E-10 | 0 |
| 13 | 0 | -3.18719E-04 | -1.08089E-06 | 3.22456E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.23 | mm | 0.0249 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.33 deg, position 1 | 4.28 | mm | 0.0856 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 12.1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.94 | mm | 0.0358 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 24 | mm | 0.096 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
