# Zoom lens, 7 elements, 4.43 to 20.85 mm, f/2.88 to 6.06

- lens: US7961405B2/example-1
- source: US7961405B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.43 to 20.85
- f_number: 2.88 to 6.06
- half_field_deg: 36.73 to 10.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus including the
same". It has 7 elements and 4 aspheric surfaces. The focal length is 4.43 to 20.85 mm at f/2.88 to
6.06, with a half field of 36.73 to 10.53 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 4.43 | 2.88 | 36.73 | 13.24 | 3.29 | 3.24 |
| 2 | 10.29 | 4.09 | 20.64 | 3.92 | 10.18 | 3.15 |
| 3 | 20.85 | 6.06 | 10.53 | 0.35 | 22.42 | 3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -70.635 | 1.05 | 1.84954 / 40.1 | element 1, asphere |
| 2 | 5.476 | 1.81 | air | asphere |
| 3 | 9.457 | 1.7 | 1.92286 / 18.9 | element 2 |
| 4 | 20.952 | d4 | air |  |
| 5 | 5.724 | 1.56 | 1.84954 / 40.1 | element 3, asphere |
| 6 | 75.396 | 0.2 | air |  |
| 7 | 7.154 | 1.1 | 1.6968 / 55.5 | element 4 |
| 8 | -38.616 | 0.4 | 1.80518 / 25.4 | element 5 |
| 9 | 3.768 | 0.81 | air |  |
| 10 | 61.821 | 0.9 | 1.6968 / 55.5 | element 6 |
| 11 | -16.566 | 0.5 | air |  |
| 12 | infinity | 0 | air | stop |
| 13 | infinity | d13 | air |  |
| 14 | 53.898 | 1.7 | 1.6935 / 53.2 | element 7, asphere |
| 15 | -19.698 | d15 | air |  |
| 16 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 17 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -107.33 | 4.04232E-05 | 1.9693E-06 | -4.86549E-08 | 2.57221E-10 |
| 2 | -2.49863 | 1.45353E-03 | -1.88947E-05 | 6.50736E-07 | -1.22778E-08 |
| 5 | -0.252946 | -2.90139E-04 | -6.10419E-06 | 2.36183E-07 | -1.70905E-08 |
| 14 | -921.809 | 4.61945E-04 | -3.30079E-05 | 1.21214E-06 | -1.83285E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.43 | mm | 0.0177 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.73 deg, position 1 | 3.31 | mm | 0.0662 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 10.29 | mm | 0.0412 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.64 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 20.85 | mm | 0.0834 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.53 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 2.8934), `ih_2` (calculated 3.78925): the printed height is
  that without distortion.
