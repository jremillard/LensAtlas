# Zoom lens, 14 elements, 3.65 to 42.02 mm, f/1.65 to 3

- lens: US8599493B2/example-2
- source: US8599493B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.65 to 42.02
- f_number: 1.65 to 3
- half_field_deg: 39.45 to 4.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 2 aspheric surfaces. The focal length is 3.65 to 42.02
mm at f/1.65 to 3, with a half field of 39.45 to 4.08 degrees. The table gives 3 positions.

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
| 1 | 3.65 | 1.65 | 39.45 | 0.7 | 32.31 | 7.81 | 7.43 | 0.492918 |
| 2 | 18.93 | 2.68 | 9 | 23.34 | 9.67 | 3.64 | 11.6 | 0.497778 |
| 3 | 42.02 | 3 | 4.08 | 30.49 | 2.52 | 5.24 | 10 | 0.50073 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.6 | 1.8 | 1.84666 / 23.9 | element 1 |
| 2 | 35.908 | 9.12 | air |  |
| 3 | -120.693 | 3.08 | 1.48749 / 70.2 | element 2 |
| 4 | -60.255 | 2.51 | air |  |
| 5 | -38.556 | 1.7 | 1.8061 / 33.3 | element 3 |
| 6 | -149.767 | 4.93 | 1.7725 / 49.6 | element 4 |
| 7 | -47.67 | 0.2 | air |  |
| 8 | 56.584 | 6.41 | 1.60311 / 60.6 | element 5 |
| 9 | -111.309 | 0.15 | air |  |
| 10 | 31.613 | 4.16 | 1.60311 / 60.6 | element 6 |
| 11 | 99.108 | d11 | air |  |
| 12 | 51.558 | 0.7 | 1.83481 / 42.7 | element 7 |
| 13 | 7.588 | 4.56 | air |  |
| 14 | -25.58 | 0.6 | 1.804 / 46.6 | element 8 |
| 15 | 20.458 | 0.58 | air |  |
| 16 | 16.326 | 2.73 | 1.92286 / 18.9 | element 9 |
| 17 | 262.277 | d17 | air |  |
| 18 | infinity | 0.8 | air | stop |
| 19 | 9.103 | 3.8 | 1.58313 / 59.4 | element 10, asphere |
| 20 | -200.45 | 2.04 | air | asphere |
| 21 | 18.423 | 0.7 | 1.834 / 37.2 | element 11 |
| 22 | 8.216 | d22 | air |  |
| 23 | 13.608 | 1.66 | 1.60311 / 60.6 | element 12 |
| 24 | -28.507 | 0.17 | air |  |
| 25 | 21.864 | 1.97 | 1.60311 / 60.6 | element 13 |
| 26 | -13.045 | 0.6 | 1.84666 / 23.9 | element 14 |
| 27 | 77.145 | d27 | air |  |
| 28 | infinity | 4.2 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A5 | A7 | A9 |
|---|---|---|---|---|---|
| 19 | -0.831003 | 6.7117E-05 | 1.09709E-05 | -3.20256E-08 | 5.31716E-10 |
| 20 | 0 | 8.19723E-05 | 1.95052E-05 | -3.12293E-07 | 2.53983E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.65 | mm | 0.0146 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.45 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 18.93 | mm | 0.0757 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.0 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 42.02 | mm | 0.168 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.08 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.65961): the printed height is that without distortion.
