# Zoom lens, 8 elements, 6.45 to 30.99 mm, f/3.8 to 5.82

- lens: US7760441B2/example-4
- source: US7760441B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.45 to 30.99
- f_number: 3.8 to 5.82
- half_field_deg: 32.23 to 7.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus incorporating
the same". It has 8 elements and 6 aspheric surfaces. The focal length is 6.45 to 30.99 mm at f/3.8
to 5.82, with a half field of 32.23 to 7.04 degrees. The table gives 5 positions.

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
| 1 | 6.45 | 3.8 | 32.23 | 0.4 | 10.43 | 3.95 | 3.64 |
| 2 | 9.28 | 4.7 | 23.3 | 1.08 | 7.92 | 8.03 | 2.92 |
| 3 | 13.86 | 5 | 15.38 | 4.83 | 5.37 | 8.71 | 3.89 |
| 4 | 20.72 | 5.44 | 10.34 | 8.26 | 3.84 | 10.8 | 3.16 |
| 5 | 30.99 | 5.82 | 7.04 | 10.73 | 1.4 | 12.26 | 3.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.732 | 0.7 | 1.84666 / 23.78 | element 1 |
| 2 | 13.986 | 3.34 | 1.58313 / 59.38 | element 2 |
| 3 | -45.78 | d3 | air | asphere |
| 4 | -20.27 | 0.7 | 1.52542 / 55.78 | element 3, asphere |
| 5 | 8.571 | 2.38 | air | asphere |
| 6 | -9.894 | 0.53 | 1.804 / 46.57 | element 4 |
| 7 | 29.964 | 1.35 | 1.92286 / 18.9 | element 5 |
| 8 | -33.294 | d8 | air |  |
| 9 | infinity | 0 | air | stop |
| 10 | 4.723 | 2.5 | 1.58313 / 59.38 | element 6, asphere |
| 11 | -13.496 | 0.5 | air | asphere |
| 12 | 6.692 | 1.3 | 1.92286 / 18.9 | element 7 |
| 13 | 3.35 | d13 | air |  |
| 14 | 33.603 | 1.99 | 1.8061 / 40.92 | element 8, asphere |
| 15 | -21.85 | d15 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -7.057 | 1.05631E-05 | 2.58296E-07 | -7.15692E-09 | 6.55564E-11 |
| 4 | -50.483 | 5.03604E-04 | -1.55886E-05 | 3.54867E-07 | -3.55011E-09 |
| 5 | 0.508 | 8.33489E-04 | 1.33975E-05 | -2.05271E-06 | 8.4431E-08 |
| 10 | -2.131 | 1.32971E-03 | -2.25779E-05 | 7.72276E-07 | 1.86111E-09 |
| 11 | 6.891 | 1.00237E-03 | 5.07038E-06 | 4.73737E-07 | 5.99148E-10 |
| 14 | -80.919 | 3.5513E-04 | 8.43817E-07 | -1.68853E-07 | 3.23415E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45 | mm | 0.0258 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.23 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.43 | mm | 0.0217 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 9.28 | mm | 0.0371 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.3 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.72 | mm | 0.0189 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 13.86 | mm | 0.0554 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.38 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.69 | mm | 0.0228 | printed | TABLE-US-00004 or the text next to it |
| f_4 | focal length | position 4 | 20.72 | mm | 0.0829 | printed | TABLE-US-00004 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 10.34 deg, position 4 | 3.84 | mm | 0.0768 | printed | TABLE-US-00004 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 4.96 | mm | 0.0198 | printed | TABLE-US-00004 or the text next to it |
| f_5 | focal length | position 5 | 30.99 | mm | 0.124 | printed | TABLE-US-00004 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 7.04 deg, position 5 | 3.84 | mm | 0.0768 | printed | TABLE-US-00004 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 5.05 | mm | 0.0202 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- **Doubtful value** `bf_1` (calculated 5.37853): the patent means something else, or the number is
  misprinted.
- **Doubtful values** `bf_2` (calculated 4.65258), `bf_3` (calculated 5.62975), `bf_4` (calculated
  4.89226), `bf_5` (calculated 4.97633): printed BF equals the table spaces with plates as
  thickness/index (total lens length adds up); the paraxial focus of the printed data differs
  slightly.
