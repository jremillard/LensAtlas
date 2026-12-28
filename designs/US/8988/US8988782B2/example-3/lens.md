# Zoom lens, 8 elements, 3.69 to 19.5 mm, f/2.88 to 6.06

- lens: US8988782B2/example-3
- source: US8988782B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.69 to 19.5
- f_number: 2.88 to 6.06
- half_field_deg: 41.81 to 11.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 8 elements and 7 aspheric surfaces. The focal length is 3.69 to 19.5 mm
at f/2.88 to 6.06, with a half field of 41.81 to 11.24 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 3.69 | 2.88 | 41.81 | 16.75 | 1.08 | 1.86 | 3.58 |
| 2 | 11.58 | 4.47 | 18.5 | 2.73 | 8.55 | 3.22 | 4.13 |
| 3 | 19.5 | 6.06 | 11.24 | 1.14 | 8.85 | 13.34 | 3.1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -349.186 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 4.61 | 2.2 | air | asphere |
| 3 | 9.94 | 1.65 | 2.00272 / 19.3 | element 2 |
| 4 | 22.506 | d4 | air |  |
| 5 | infinity | -0.3 | air |  |
| 6 | 6.052 | 1.32 | 1.83441 / 37.3 | element 3, asphere |
| 7 | -459.909 | 0.2 | air | asphere |
| 8 | 8.648 | 1.1 | 1.497 / 81.5 | element 4 |
| 9 | 26.607 | 0.4 | 1.92286 / 20.9 | element 5 |
| 10 | 4.759 | 1.23 | air |  |
| 11 | -50.367 | 1 | 1.55332 / 71.7 | element 6 |
| 12 | -6.834 | 0.5 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | 22.181 | 0.7 | 1.55332 / 71.7 | element 7 |
| 15 | 10.223 | d15 | air | asphere |
| 16 | 22.546 | 1.58 | 1.58313 / 59.4 | element 8 |
| 17 | -16.9 | d17 | air | asphere |
| 18 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1829.17 | -1.74088E-04 | 2.8607E-06 | -3.25948E-08 | 1.94661E-10 |
| 2 | -1.72657 | 8.86009E-04 | -1.6838E-05 | 2.55783E-07 | -2.13899E-09 |
| 6 | -0.26002 | -1.95054E-04 | -1.11712E-05 | 3.00629E-06 | -2.40089E-07 |
| 7 | -1143.75 | 4.08192E-04 | -4.09463E-06 | 2.16565E-06 | -2.42695E-07 |
| 12 | -0.277497 | -1.06955E-04 | -1.56331E-05 | 2.86732E-07 | 1.4509E-07 |
| 15 | 1.58372 | -2.52075E-04 | 8.16426E-06 | -1.5482E-06 | 6.99933E-08 |
| 17 | 2.47041 | 4.39509E-04 | -1.64707E-05 | 6.58136E-07 | -1.05048E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.69 | mm | 0.0148 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.48 | mm | 0.0179 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.81 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 11.58 | mm | 0.0463 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.03 | mm | 0.0201 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.5 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 19.5 | mm | 0.078 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.24 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.85396), `ih_3` (calculated 3.99125): the printed height
  is that without distortion.
