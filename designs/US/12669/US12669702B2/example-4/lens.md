# Camera lens, 15 elements, 34 mm, f/1.45

- lens: US12669702B2/example-4
- source: US12669702B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34
- f_number: 1.45
- half_field_deg: 32.47
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus".
It has 15 elements and 3 aspheric surfaces. The focal length is 34 mm at f/1.45, with a half field
of 32.47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1008.881 | 2.2 | 1.58313 / 59.4 | element 1 |
| 2 | 37.867 | 9.77 | air | asphere |
| 3 | -33.792 | 2.26 | 1.51633 / 64.1 | element 2 |
| 4 | 150.22 | 0.92 | air |  |
| 5 | 56.563 | 11.24 | 1.72916 / 54.7 | element 3 |
| 6 | -25.521 | 1.4 | 1.85478 / 24.8 | element 4 |
| 7 | -47.329 | 5 | air |  |
| 8 | 69.263 | 4.62 | 1.92286 / 20.9 | element 5 |
| 9 | -143.958 | 1.4 | 1.77047 / 29.7 | element 6 |
| 10 | -372.741 | 1 | air |  |
| 11 | 34.774 | 6.44 | 1.59522 / 67.7 | element 7 |
| 12 | -159.435 | 1.2 | 1.77047 / 29.7 | element 8 |
| 13 | 39.476 | 4.14 | air |  |
| 14 | infinity | 9.61 | air | stop |
| 15 | -20.038 | 1.2 | 1.77047 / 29.7 | element 9 |
| 16 | 65.751 | 3.53 | 1.59522 / 67.7 | element 10 |
| 17 | -138.789 | 0.15 | air |  |
| 18 | 69.921 | 9.71 | 1.59522 / 67.7 | element 11 |
| 19 | -32.397 | 0.15 | air |  |
| 20 | 99.627 | 7.27 | 1.7645 / 49.1 | element 12, asphere |
| 21 | -39.978 | 1 | air | asphere |
| 22 | 312.128 | 7.93 | 2.001 / 29.1 | element 13 |
| 23 | -44.888 | 1.2 | 1.738 / 32.3 | element 14 |
| 24 | 49.387 | 7.45 | air |  |
| 25 | -38.427 | 1.2 | 1.6134 / 44.3 | element 15 |
| 26 | -100.507 | 11.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 3.40116E-06 | 3.0375E-10 | 2.83362E-11 | 0 |
| 20 | 0 | -7.2552E-06 | -5.03423E-09 | -4.0655E-12 | 1.24966E-14 |
| 21 | 0 | 4.93121E-06 | -4.25761E-09 | -7.38139E-12 | 3.02796E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34 | mm | 0.136 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.47 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 20.0495): the printed height is that without distortion.
