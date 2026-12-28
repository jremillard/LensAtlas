# Camera lens, 16 elements, 34 mm, f/1.45

- lens: US11971607B2/example-2
- source: US11971607B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 16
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
It has 16 elements and 2 aspheric surfaces. The focal length is 34 mm at f/1.45, with a half field
of 32.47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 305.56 | 2.6 | 1.58313 / 59.4 | element 1 |
| 2 | 26.693 | 7.22 | air | asphere |
| 3 | 111.981 | 2.78 | 2.001 / 29.1 | element 2 |
| 4 | 1598.387 | 6.26 | air |  |
| 5 | -41.621 | 1.7 | 1.54072 / 47.2 | element 3 |
| 6 | 309.463 | 0.77 | air |  |
| 7 | 56.088 | 10.76 | 1.76385 / 48.5 | element 4 |
| 8 | -43.941 | 1.7 | 1.85478 / 24.8 | element 5 |
| 9 | -76.336 | 7.05 | air |  |
| 10 | 53.699 | 2.92 | 1.76385 / 48.5 | element 6 |
| 11 | 184.069 | 0.15 | air |  |
| 12 | 27.287 | 3.94 | 1.91082 / 35.3 | element 7 |
| 13 | 56.989 | 1.4 | 1.738 / 32.3 | element 8 |
| 14 | 19.071 | 9.3 | air |  |
| 15 | infinity | 4.96 | air | stop |
| 16 | -25.785 | 6.78 | 1.497 / 81.5 | element 9 |
| 17 | -15.125 | 1.2 | 1.72047 / 34.7 | element 10 |
| 18 | -56.302 | 0.2 | air |  |
| 19 | 67.909 | 10.53 | 1.43875 / 94.7 | element 11 |
| 20 | -28.975 | 0.2 | air |  |
| 21 | 299.811 | 5.45 | 1.85135 / 40.1 | element 12, asphere |
| 22 | -55.256 | 1.2 | air |  |
| 23 | 48.414 | 6.49 | 1.95375 / 32.3 | element 13 |
| 24 | -211.5 | 1.7 | 1.738 / 32.3 | element 14 |
| 25 | 25.843 | 6.03 | air |  |
| 26 | 191.537 | 8.12 | 1.497 / 81.5 | element 15 |
| 27 | -35.708 | 1.6 | 1.6134 / 44.3 | element 16 |
| 28 | 341.25 | 12.96 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -2.71577E-06 | -2.69024E-09 | -2.3874E-12 | -1.21757E-16 | -1.60572E-19 |
| 21 | 0 | -6.07205E-06 | 1.22182E-11 | -5.33869E-12 | 6.11074E-15 | -1.22548E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34 | mm | 0.136 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 12.96 | mm | 0.0518 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.47 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
