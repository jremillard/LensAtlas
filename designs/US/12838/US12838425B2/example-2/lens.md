# Camera lens, 15 elements, 27.62 mm, f/1.24

- lens: US12838425B2/example-2
- source: US12838425B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.62
- f_number: 1.24
- half_field_deg: 34.33
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus".
It has 15 elements and 2 aspheric surfaces. The focal length is 27.62 mm at f/1.24, with a half
field of 34.33 degrees.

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
- Half field: 34.33 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.764 | 1.3 | 1.60311 / 60.6 | element 1 |
| 2 | 27.757 | 11 | air |  |
| 3 | -35.589 | 1.21 | 1.497 / 81.5 | element 2 |
| 4 | 46.961 | 3.5 | air |  |
| 5 | 54.948 | 10.94 | 1.76385 / 48.5 | element 3 |
| 6 | -27.209 | 1.3 | 1.85478 / 24.8 | element 4 |
| 7 | -234.377 | 0.2 | air |  |
| 8 | 209.866 | 4.51 | 2.00069 / 25.5 | element 5 |
| 9 | -96.169 | 0.2 | air |  |
| 10 | 295.467 | 3.76 | 1.76385 / 48.5 | element 6 |
| 11 | -123.342 | 10.04 | air |  |
| 12 | infinity | 10.03 | air | stop |
| 13 | -31.294 | 2 | 1.673 / 38.3 | element 7 |
| 14 | 43.809 | 6.79 | 1.8919 / 37.1 | element 8 |
| 15 | -76.299 | 5 | air |  |
| 16 | -42.414 | 6.23 | 1.43875 / 94.7 | element 9 |
| 17 | -21.158 | 1 | 1.77047 / 29.7 | element 10 |
| 18 | -35.162 | 0.2 | air |  |
| 19 | 35.666 | 9.77 | 1.43875 / 94.7 | element 11 |
| 20 | -52.978 | 0.2 | air |  |
| 21 | 195.038 | 4.44 | 1.804 / 46.5 | element 12, asphere |
| 22 | -84.967 | 1.45 | air | asphere |
| 23 | 56.435 | 5.11 | 1.91082 / 35.3 | element 13 |
| 24 | -165.698 | 1.25 | 1.77047 / 29.7 | element 14 |
| 25 | 28.523 | 8.85 | air |  |
| 26 | -38.32 | 1.2 | 1.6516 / 58.5 | element 15 |
| 27 | -57.201 | 11.54 | air |  |
| 28 | infinity | 1 | 1.51633 / 64.1 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 21 | 0 | -9.08036E-06 | 2.48605E-09 | 4.53982E-12 | 1.97345E-13 | -2.97642E-16 |
| 22 | 0 | -5.91166E-07 | 5.59824E-09 | 4.96338E-12 | 1.93055E-13 | -2.48779E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.62 | mm | 0.11 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 13.54 | mm | 0.0542 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 34.33 deg | 18.86 | mm | 0.377 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 16.9519): the printed height is that without distortion.
