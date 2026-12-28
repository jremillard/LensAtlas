# Zoom lens, 13 elements, 4.9 to 41.76 mm, f/3.29 to 6.07

- lens: US8928989B2/example-2
- source: US8928989B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.9 to 41.76
- f_number: 3.29 to 6.07
- half_field_deg: 34.25 to 5.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 13 elements and 4 aspheric surfaces. The focal length is 4.9 to 41.76 mm at
f/3.29 to 6.07, with a half field of 34.25 to 5.3 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d23 | d25 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.9 | 3.29 | 34.25 | 0.8 | 4.56 | 12.34 | 1.65 | 4.68 | 8.55 | 0.500129 |
| 2 | 14.24 | 4.69 | 15.22 | 8.56 | 0.88 | 4.83 | 9.16 | 8.13 | 5.1 | 0.485141 |
| 3 | 41.76 | 6.07 | 5.3 | 17.3 | 0.81 | 0.4 | 13.59 | 10.81 | 2.42 | 0.458433 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.569 | 1.2 | 1.84666 / 23.9 | element 1 |
| 2 | 19.807 | 3.6 | 1.59282 / 68.6 | element 2 |
| 3 | 69.358 | 0.11 | air |  |
| 4 | 23.456 | 2.7 | 1.7725 / 49.6 | element 3 |
| 5 | 73.065 | d5 | air |  |
| 6 | 117.517 | 1.2 | 1.864 / 40.6 | element 4 |
| 7 | 6.215 | 3.73 | air | asphere |
| 8 | -12.077 | 0.7 | 1.883 / 40.8 | element 5 |
| 9 | 30.45 | 0.12 | air |  |
| 10 | 18.308 | 2 | 1.92286 / 18.9 | element 6 |
| 11 | -26.183 | d11 | air |  |
| 12 | infinity | 8 | air |  |
| 13 | infinity | 0.69 | air |  |
| 14 | -25.508 | 0.65 | 1.7725 / 49.6 | element 7 |
| 15 | -49.142 | d15 | air |  |
| 16 | 9.848 | 2.1 | 1.55332 / 71.7 | element 8, asphere |
| 17 | -34.828 | 1.11 | air | asphere |
| 18 | infinity | 1.11 | air | stop |
| 19 | 12.978 | 0.65 | 1.84666 / 23.9 | element 9 |
| 20 | 8.181 | 1.63 | air |  |
| 21 | 15.449 | 2.9 | 1.48749 / 70.2 | element 10 |
| 22 | -8.986 | 0.65 | 1.883 / 40.8 | element 11 |
| 23 | -14.14 | d23 | air |  |
| 24 | -49.593 | 0.8 | 1.60311 / 60.6 | element 12 |
| 25 | 12.334 | d25 | air |  |
| 26 | 14.792 | 3 | 1.48749 / 70.2 | element 13, asphere |
| 27 | -15.612 | d27 | air |  |
| 28 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 29 | infinity | 1.5 | air |  |
| 30 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -5.94099E-05 | -2.81478E-06 | 1.22686E-07 | -2.51021E-09 |
| 16 | -0.343698 | -3.65178E-05 | -7.24008E-07 | 1.2083E-08 | 0 |
| 17 | -30.2555 | 2.39378E-05 | 0 | 0 | 0 |
| 26 | 0 | -6.71413E-05 | -5.68829E-07 | 6.2134E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.9 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.25 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 14.24 | mm | 0.057 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.22 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 41.76 | mm | 0.167 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.3 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.94459): the printed height is that without distortion.
