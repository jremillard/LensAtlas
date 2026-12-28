# Camera lens, 12 elements, 24.34 mm, f/1.8

- lens: US12838425B2/example-3
- source: US12838425B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.34
- f_number: 1.8
- half_field_deg: 37.81
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus".
It has 12 elements and 2 aspheric surfaces. The focal length is 24.34 mm at f/1.8, with a half field
of 37.81 degrees.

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
- Half field: 37.81 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.591 | 1.3 | 1.8515 / 40.8 | element 1 |
| 2 | 23.921 | 8.81 | air |  |
| 3 | 216.106 | 1.22 | 1.497 / 81.5 | element 2 |
| 4 | 23 | 8.95 | 1.883 / 40.8 | element 3 |
| 5 | 224.462 | 0.19 | air |  |
| 6 | 34.721 | 1.99 | 2.001 / 29.1 | element 4 |
| 7 | 44.344 | 0.19 | air |  |
| 8 | 44.356 | 1.99 | 1.497 / 81.5 | element 5 |
| 9 | 25.687 | 8.59 | air |  |
| 10 | 21.924 | 1.29 | 1.497 / 81.5 | element 6 |
| 11 | 15.85 | 7.1 | air |  |
| 12 | infinity | 3.74 | air | stop |
| 13 | -55.083 | 8.57 | 1.497 / 81.5 | element 7 |
| 14 | -15.165 | 1.16 | 1.85478 / 24.8 | element 8 |
| 15 | -28.994 | 7.49 | air |  |
| 16 | 55.8 | 11.13 | 1.497 / 81.5 | element 9 |
| 17 | -30.538 | 2.01 | air |  |
| 18 | 181.35 | 5.25 | 1.804 / 46.5 | element 10, asphere |
| 19 | -68.044 | 2.41 | air | asphere |
| 20 | 123.519 | 10.33 | 1.804 / 46.5 | element 11 |
| 21 | -26.172 | 1.2 | 1.6134 / 44.3 | element 12 |
| 22 | 23.632 | 23.58 | air |  |
| 23 | infinity | 1 | 1.51633 / 64.1 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 18 | 0 | -4.84049E-06 | 6.66659E-09 | -9.57538E-11 | 3.49919E-13 | -7.42226E-16 |
| 19 | 0 | 6.01015E-06 | 5.60753E-09 | -4.96845E-11 | 1.97676E-13 | -4.44356E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.34 | mm | 0.0974 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 25.58 | mm | 0.102 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.81 deg | 18.89 | mm | 0.378 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 16.8794): the printed height is that without distortion.
