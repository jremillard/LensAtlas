# Zoom lens, 13 elements, 5.22 to 88.67 mm, f/3.46 to 6.08

- lens: US8953251B2/example-2
- source: US8953251B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.22 to 88.67
- f_number: 3.46 to 6.08
- half_field_deg: 32.84 to 2.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 13 elements and 4 aspheric surfaces. The focal length is 5.22 to 88.67 mm at
f/3.46 to 6.08, with a half field of 32.84 to 2.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d24 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.22 | 3.46 | 32.84 | 0.55 | 6.36 | 18.27 | 3.13 | 10.41 | 5.11 |
| 2 | 15.21 | 4.29 | 14.29 | 7.56 | 0.75 | 8.37 | 13.03 | 6.41 | 9.11 |
| 3 | 88.67 | 6.08 | 2.5 | 17.07 | 0.74 | 0.42 | 20.98 | 11.87 | 3.65 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.25 | 0.88 | 2.00069 / 25.5 | element 1 |
| 2 | 19.865 | 4.75 | 1.48749 / 70.2 | element 2 |
| 3 | -114.524 | 0.06 | air |  |
| 4 | 20.305 | 2.63 | 1.883 / 40.8 | element 3 |
| 5 | 154.202 | d5 | air |  |
| 6 | 376.132 | 0.81 | 1.85135 / 40.1 | element 4 |
| 7 | 6.336 | 3.5 | air | asphere |
| 8 | -11.8 | 0.5 | 1.883 / 40.8 | element 5 |
| 9 | 66.529 | 0.19 | air |  |
| 10 | 21.573 | 1.88 | 1.95906 / 17.5 | element 6 |
| 11 | -39.247 | d11 | air |  |
| 12 | infinity | 8.38 | 1.834 / 37.2 |  |
| 13 | infinity | 1.25 | air |  |
| 14 | -23.619 | 0.5 | 1.48749 / 70.2 | element 7 |
| 15 | -70.831 | d15 | air |  |
| 16 | 10.724 | 2.63 | 1.55332 / 71.7 | element 8, asphere |
| 17 | -37.728 | 1 | air | asphere |
| 18 | infinity | 1.25 | air | stop |
| 19 | 9.025 | 0.63 | 1.90366 / 31.3 | element 9 |
| 20 | 7.221 | 2.25 | air |  |
| 21 | 112.601 | 4 | 1.58313 / 59.4 | element 10, asphere |
| 22 | -5.531 | 0.5 | 1.83481 / 42.7 | element 11 |
| 23 | -14.093 | 0.75 | air |  |
| 24 | infinity | d24 | air |  |
| 25 | -77.506 | 0.5 | 1.80518 / 25.4 | element 12 |
| 26 | 45.811 | d26 | air |  |
| 27 | 17.841 | 2.63 | 1.60311 / 60.6 | element 13 |
| 28 | -43.264 | d28 | air |  |
| 29 | infinity | 0.38 | 1.51633 / 64.1 |  |
| 30 | infinity | 1.63 | air |  |
| 31 | infinity | 0.63 | 1.51633 / 64.1 |  |
| 32 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.137037 | -1.21694E-04 | -2.46723E-07 | -2.29008E-08 | -4.8284E-10 |
| 16 | 0.353907 | -1.71593E-04 | 4.83183E-06 | -2.00888E-07 | -6.58057E-10 |
| 17 | 0 | -3.96853E-06 | 6.51084E-06 | -2.6972E-07 | 0 |
| 21 | 0 | 1.75475E-04 | 4.87085E-06 | 1.4282E-08 | 1.03278E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.22 | mm | 0.0209 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.84 deg, position 1 | 3.37 | mm | 0.0674 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 15.21 | mm | 0.0608 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.29 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 88.67 | mm | 0.355 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.5 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.99977): the printed height is that without distortion.
- **Doubtful values** `bf_2` (calculated 0.424505), `bf_3` (calculated 0.334315): printed BF 0.50 is
  just the last tabulated spacing to the image plane, not a computed paraxial focus, which lies
  short of it at this position.
