# Zoom lens, 14 elements, 3.4 to 33.99 mm, f/1.65 to 3

- lens: US8599493B2/example-1
- source: US8599493B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.4 to 33.99
- f_number: 1.65 to 3
- half_field_deg: 41.41 to 5.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 2 aspheric surfaces. The focal length is 3.4 to 33.99 mm
at f/1.65 to 3, with a half field of 41.41 to 5.04 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d11 | d17 | d22 | d27 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.4 | 1.65 | 41.41 | 0.8 | 30.52 | 6.07 | 4.68 | 0.49481 |
| 2 | 16.51 | 2.68 | 10.3 | 22.09 | 9.24 | 3.05 | 7.7 | 0.484616 |
| 3 | 33.99 | 3 | 5.04 | 28.81 | 2.51 | 5.13 | 5.62 | 0.495926 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.068 | 2.2 | 2.00069 / 25.5 | element 1 |
| 2 | 35.07 | 8.46 | air |  |
| 3 | -1192.69 | 4.7 | 1.48749 / 70.2 | element 2 |
| 4 | -80.519 | 3.97 | air |  |
| 5 | -35.196 | 2 | 1.69895 / 30.1 | element 3 |
| 6 | -4022.775 | 5.26 | 1.804 / 46.6 | element 4 |
| 7 | -49.538 | 0.2 | air |  |
| 8 | 82.474 | 5.12 | 1.60311 / 60.6 | element 5 |
| 9 | -81.176 | 0.2 | air |  |
| 10 | 32.774 | 4.14 | 1.6968 / 55.5 | element 6 |
| 11 | 155.749 | d11 | air |  |
| 12 | 35.78 | 0.7 | 1.83481 / 42.7 | element 7 |
| 13 | 7.479 | 4.52 | air |  |
| 14 | -30.808 | 0.7 | 1.804 / 46.6 | element 8 |
| 15 | 21.273 | 0.66 | air |  |
| 16 | 15.903 | 1.97 | 1.95906 / 17.5 | element 9 |
| 17 | 76.029 | d17 | air |  |
| 18 | infinity | 0.7 | air | stop |
| 19 | 9.4 | 3.31 | 1.6935 / 53.2 | element 10, asphere |
| 20 | 1048.075 | 2.17 | air | asphere |
| 21 | 21.485 | 0.7 | 1.8061 / 33.3 | element 11 |
| 22 | 8.085 | d22 | air |  |
| 23 | 12.681 | 2.13 | 1.6968 / 55.5 | element 12 |
| 24 | -34.677 | 0.3 | air |  |
| 25 | 30.396 | 3.35 | 1.60311 / 60.6 | element 13 |
| 26 | -9.995 | 0.7 | 1.92286 / 18.9 | element 14 |
| 27 | -464.076 | d27 | air |  |
| 28 | infinity | 4.2 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A5 | A7 | A9 |
|---|---|---|---|---|---|
| 19 | -0.645262 | 6.34587E-05 | 7.85935E-06 | 1.74595E-07 | -2.57266E-10 |
| 20 | 0 | 1.10048E-04 | 2.44525E-05 | -1.79303E-07 | 1.49523E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.41 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 16.51 | mm | 0.066 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.3 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 33.99 | mm | 0.136 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.04 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.62717): the printed height is that without distortion.
