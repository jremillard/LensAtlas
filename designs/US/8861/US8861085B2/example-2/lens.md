# Camera lens, 8 elements, 28.49 mm, f/2.86

- lens: US8861085B2/example-2
- source: US8861085B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.49
- f_number: 2.86
- half_field_deg: 37.22
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Fixed focal length lens having image
stabilization function and optical apparatus". It has 8 elements and one aspheric surface. The focal
length is 28.49 mm at f/2.86, with a half field of 37.22 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.313 | 3.6 | 1.51633 / 64.1 | element 1 |
| 2 | 285.101 | 0.1 | air |  |
| 3 | 38.374 | 1.5 | 1.6516 / 58.5 | element 2 |
| 4 | 19.3 | 6.42 | air |  |
| 5 | 261.911 | 1.5 | 1.58913 / 61.1 | element 3 |
| 6 | 23.197 | 10.93 | air |  |
| 7 | 26.693 | 3.58 | 1.83481 / 42.7 | element 4 |
| 8 | -1395.633 | 7.14 | air |  |
| 9 | 9611.001 | 1.79 | 1.72916 / 54.7 | element 5 |
| 10 | -124.326 | 1.19 | air |  |
| 11 | infinity | 4 | air | stop |
| 12 | -16.832 | 3 | 1.80518 / 25.4 | element 6 |
| 13 | 600.919 | 1.11 | air |  |
| 14 | 172.114 | 3.72 | 1.755 / 52.3 | element 7 |
| 15 | -21.371 | 0.68 | air |  |
| 16 | -156.061 | 2.75 | 1.58313 / 59.4 | element 8, asphere |
| 17 | -30.556 | 39.66 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | -2.13949E-05 | -1.04037E-08 | -9.66743E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.49 | mm | 0.114 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 39.66 | mm | 0.159 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.22 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
- **Doubtful value** `ih` (calculated 21.1927): the printed height is that without distortion.
