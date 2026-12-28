# Zoom lens, 14 elements, 3.64 to 53 mm, f/1.65 to 3

- lens: US8599493B2/example-3
- source: US8599493B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.64 to 53
- f_number: 1.65 to 3
- half_field_deg: 39.47 to 3.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 2 aspheric surfaces. The focal length is 3.64 to 53 mm
at f/1.65 to 3, with a half field of 39.47 to 3.24 degrees. The table gives 3 positions.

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
| 1 | 3.64 | 1.65 | 39.47 | 0.7 | 32.5 | 7.57 | 6.33 | 0.4063 |
| 2 | 21.83 | 2.68 | 7.83 | 23.81 | 9.39 | 3.45 | 10.45 | 0.4044 |
| 3 | 53 | 3 | 3.24 | 31.11 | 2.1 | 8.22 | 5.68 | 0.394085 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.332 | 1.8 | 1.84666 / 23.9 | element 1 |
| 2 | 36.157 | 8.51 | air |  |
| 3 | -121.701 | 3.39 | 1.48749 / 70.2 | element 2 |
| 4 | -61.069 | 2.39 | air |  |
| 5 | -38.575 | 1.7 | 1.8061 / 33.3 | element 3 |
| 6 | -417.343 | 5.9 | 1.7725 / 49.6 | element 4 |
| 7 | -47 | 0.2 | air |  |
| 8 | 59.328 | 6.28 | 1.60311 / 60.6 | element 5 |
| 9 | -100.922 | 0.15 | air |  |
| 10 | 30.748 | 4.08 | 1.60311 / 60.6 | element 6 |
| 11 | 93.476 | d11 | air |  |
| 12 | 65.859 | 0.7 | 1.83481 / 42.7 | element 7 |
| 13 | 7.655 | 4.5 | air |  |
| 14 | -25.619 | 0.6 | 1.804 / 46.6 | element 8 |
| 15 | 20.38 | 0.42 | air |  |
| 16 | 15.991 | 2.28 | 1.92286 / 18.9 | element 9 |
| 17 | 266.78 | d17 | air |  |
| 18 | infinity | 0.8 | air | stop |
| 19 | 9.028 | 3.72 | 1.58313 / 59.4 | element 10, asphere |
| 20 | -303.038 | 1.83 | air | asphere |
| 21 | 17.693 | 0.7 | 1.834 / 37.2 | element 11 |
| 22 | 8.225 | d22 | air |  |
| 23 | 12.989 | 3.19 | 1.60311 / 60.6 | element 12 |
| 24 | -28.3 | 0.15 | air |  |
| 25 | 22.938 | 2.81 | 1.60311 / 60.6 | element 13 |
| 26 | -10.452 | 0.6 | 1.84666 / 23.9 | element 14 |
| 27 | 75.069 | d27 | air |  |
| 28 | infinity | 4.2 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A5 | A7 | A9 |
|---|---|---|---|---|---|
| 19 | -0.809567 | 7.14042E-05 | 1.01603E-05 | -4.78829E-08 | -2.63154E-11 |
| 20 | 0 | 9.5006E-05 | 1.68164E-05 | -3.07357E-07 | 1.98316E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.64 | mm | 0.0146 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.47 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 21.83 | mm | 0.0873 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.83 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 53 | mm | 0.212 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.24 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.65838): the printed height is that without distortion.
