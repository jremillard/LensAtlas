# Camera lens, 12 elements, 48.5 mm, f/1.45

- lens: US12669702B2/example-3
- source: US12669702B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.5
- f_number: 1.45
- half_field_deg: 24.04
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus".
It has 12 elements and 2 aspheric surfaces. The focal length is 48.5 mm at f/1.45, with a half field
of 24.04 degrees.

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
- Half field: 24.04 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -57.015 | 1.7 | 1.85478 / 24.8 | element 1 |
| 2 | 87.168 | 5.45 | air |  |
| 3 | 117.013 | 7.06 | 1.90043 / 37.4 | element 2 |
| 4 | -62.441 | 2.07 | air |  |
| 5 | 45.119 | 4.86 | 2.00069 / 25.5 | element 3 |
| 6 | 151.32 | 0.95 | air |  |
| 7 | 30.379 | 7.86 | 1.53775 / 74.7 | element 4 |
| 8 | -16569.845 | 1.4 | 1.72047 / 34.7 | element 5 |
| 9 | 20.608 | 7.27 | air |  |
| 10 | infinity | 11.98 | air | stop |
| 11 | -27.131 | 5.48 | 1.53775 / 74.7 | element 6 |
| 12 | -15.613 | 1 | 1.62004 / 36.3 | element 7 |
| 13 | -435.824 | 0.07 | air |  |
| 14 | 77.464 | 8.58 | 1.59522 / 67.7 | element 8 |
| 15 | -35.901 | 0.15 | air |  |
| 16 | 181.874 | 4.79 | 1.804 / 46.5 | element 9, asphere |
| 17 | -88.705 | 3.99 | air | asphere |
| 18 | -163.432 | 8.81 | 1.95375 / 32.3 | element 10 |
| 19 | -28.024 | 1.4 | 1.85478 / 24.8 | element 11 |
| 20 | -80.143 | 10.95 | air |  |
| 21 | -32.474 | 1.4 | 1.54814 / 45.8 | element 12 |
| 22 | -118.962 | 11.47 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -1.81642E-06 | -1.42419E-08 | 4.16156E-11 | -1.1577E-13 |
| 17 | 0 | 9.43411E-07 | -1.31177E-08 | 3.85556E-11 | -9.80429E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.5 | mm | 0.194 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.04 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 21.0323): the printed height is that without distortion.
