# Camera lens, 18 elements, 27.15 mm, f/1.24

- lens: US11971607B2/example-3
- source: US11971607B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.15
- f_number: 1.24
- half_field_deg: 38.55
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus".
It has 18 elements and 2 aspheric surfaces. The focal length is 27.15 mm at f/1.24, with a half
field of 38.55 degrees.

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
- Half field: 38.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.64 | 3 | 1.58313 / 59.4 | element 1 |
| 2 | 22.589 | 10.5 | air | asphere |
| 3 | 154.709 | 1.8 | 1.43875 / 94.7 | element 2 |
| 4 | 51.963 | 2.45 | air |  |
| 5 | 137.008 | 4.99 | 2.0509 / 26.9 | element 3 |
| 6 | -80.946 | 1.9 | 1.60342 / 38 | element 4 |
| 7 | 78.372 | 7.71 | air |  |
| 8 | -31.876 | 2 | 1.84666 / 23.8 | element 5 |
| 9 | -53.441 | 0.2 | air |  |
| 10 | 206.499 | 11.57 | 1.804 / 46.5 | element 6 |
| 11 | -25.972 | 2 | 1.6727 / 32.1 | element 7 |
| 12 | -68.758 | 3.54 | air |  |
| 13 | 84.804 | 4.83 | 2.0509 / 26.9 | element 8 |
| 14 | -182.815 | 0.15 | air |  |
| 15 | 58.378 | 7.41 | 1.43875 / 94.7 | element 9 |
| 16 | -63.46 | 1.7 | 1.738 / 32.3 | element 10 |
| 17 | 40.508 | 7.38 | air |  |
| 18 | infinity | 9.21 | air | stop |
| 19 | -43.165 | 6.62 | 1.43875 / 94.7 | element 11 |
| 20 | -19.537 | 1.4 | 1.738 / 32.3 | element 12 |
| 21 | -69.041 | 0.2 | air |  |
| 22 | 55.118 | 10.36 | 1.43875 / 94.7 | element 13 |
| 23 | -38.085 | 0.2 | air |  |
| 24 | 305.015 | 5.39 | 1.85135 / 40.1 | element 14, asphere |
| 25 | -60.849 | 1.2 | air |  |
| 26 | 79.861 | 6.81 | 2.0509 / 26.9 | element 15 |
| 27 | -73.677 | 1.7 | 1.738 / 32.3 | element 16 |
| 28 | 33.208 | 2.95 | air |  |
| 29 | 68.856 | 12.74 | 1.43875 / 94.7 | element 17 |
| 30 | -24.165 | 1.6 | 1.834 / 37.2 | element 18 |
| 31 | -107.315 | 13.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -2.51278E-06 | -4.93581E-09 | -9.79334E-12 | 2.74976E-14 | -7.88423E-17 |
| 24 | 0 | -5.43925E-06 | -2.67844E-10 | 1.15219E-12 | -1.07823E-14 | 1.0765E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.15 | mm | 0.109 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.45 | mm | 0.0538 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.55 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
