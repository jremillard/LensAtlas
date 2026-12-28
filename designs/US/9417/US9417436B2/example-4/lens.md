# Camera lens, 14 elements, 34.3 mm, f/1.45

- lens: US9417436B2/example-4
- source: US9417436B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.3
- f_number: 1.45
- half_field_deg: 32.24
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
including the same". It has 14 elements and 2 aspheric surfaces. The focal length is 34.3 mm at
f/1.45, with a half field of 32.24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.24 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.113 | 3.67 | 1.58313 / 59.4 | element 1 |
| 2 | 27.189 | 12 | air | asphere |
| 3 | -142.418 | 1.93 | 1.48749 / 70.2 | element 2 |
| 4 | 56.221 | 3.57 | air |  |
| 5 | 306.637 | 4.38 | 1.91082 / 35.3 | element 3 |
| 6 | -107.662 | 4.63 | air |  |
| 7 | -42.576 | 1.84 | 1.58144 / 40.8 | element 4 |
| 8 | 153.188 | 0.15 | air |  |
| 9 | 68.596 | 8.13 | 1.883 / 40.8 | element 5 |
| 10 | -78.813 | 0.2 | air |  |
| 11 | 116.533 | 8.32 | 1.497 / 81.5 | element 6 |
| 12 | -39.443 | 1.2 | 1.738 / 32.3 | element 7 |
| 13 | -99.315 | 7.29 | air |  |
| 14 | 43.208 | 5.78 | 1.91082 / 35.3 | element 8 |
| 15 | 1115.555 | 1.24 | air |  |
| 16 | 223.896 | 4.01 | 1.618 / 63.3 | element 9 |
| 17 | -128.145 | 1.56 | 1.738 / 32.3 | element 10 |
| 18 | 29.822 | 5.81 | air |  |
| 19 | infinity | 6.96 | air | stop |
| 20 | -21.015 | 4.04 | 1.497 / 81.5 | element 11 |
| 21 | -16.448 | 1.5 | 1.69895 / 30.1 | element 12 |
| 22 | -54.637 | 0.15 | air |  |
| 23 | 98.619 | 7.64 | 1.59522 / 67.7 | element 13 |
| 24 | -31.682 | 0.15 | air |  |
| 25 | -105.584 | 4.34 | 1.854 / 40.4 | element 14, asphere |
| 26 | -39.728 | 38.996558 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.57357E-06 | -2.21246E-09 | -5.09498E-12 | 1.13515E-14 | -1.8841E-17 |
| 25 | 0 | -7.47181E-06 | -9.29399E-10 | -6.94083E-12 | 4.32235E-15 | -3.97435E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.3 | mm | 0.137 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 39 | mm | 0.156 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.24 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
