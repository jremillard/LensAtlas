# Camera lens, 17 elements, 34 mm, f/1.24

- lens: US11971607B2/example-1
- source: US11971607B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34
- f_number: 1.24
- half_field_deg: 32.47
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus".
It has 17 elements and 2 aspheric surfaces. The focal length is 34 mm at f/1.24, with a half field
of 32.47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.457 | 3 | 1.58313 / 59.4 | element 1 |
| 2 | 26.747 | 19.23 | air | asphere |
| 3 | -46.592 | 1.9 | 1.66565 / 35.6 | element 2 |
| 4 | 110.744 | 8.76 | 2.0509 / 26.9 | element 3 |
| 5 | -64.565 | 3.12 | air |  |
| 6 | -41.338 | 2 | 1.85478 / 24.8 | element 4 |
| 7 | -82.81 | 0.2 | air |  |
| 8 | 144.476 | 12.92 | 1.76385 / 48.5 | element 5 |
| 9 | -40.675 | 2 | 1.85478 / 24.8 | element 6 |
| 10 | -64.396 | 8.73 | air |  |
| 11 | 58.201 | 5.82 | 1.95375 / 32.3 | element 7 |
| 12 | 685.542 | 0.15 | air |  |
| 13 | 39.004 | 9.23 | 1.43875 / 94.7 | element 8 |
| 14 | -124.064 | 1.7 | 1.738 / 32.3 | element 9 |
| 15 | 27.192 | 7.61 | air |  |
| 16 | infinity | 7.49 | air | stop |
| 17 | -34.76 | 5.52 | 1.43875 / 94.7 | element 10 |
| 18 | -19.548 | 1.4 | 1.72047 / 34.7 | element 11 |
| 19 | -114.254 | 0.2 | air |  |
| 20 | 77.625 | 8.92 | 1.43875 / 94.7 | element 12 |
| 21 | -34.513 | 0.2 | air |  |
| 22 | 170.198 | 6.4 | 1.85135 / 40.1 | element 13, asphere |
| 23 | -58.632 | 1.2 | air |  |
| 24 | 66.386 | 4.84 | 1.95375 / 32.3 | element 14 |
| 25 | -497.27 | 1.7 | 1.6134 / 44.3 | element 15 |
| 26 | 31.64 | 3.76 | air |  |
| 27 | 71.096 | 8.3 | 1.43875 / 94.7 | element 16 |
| 28 | -45.403 | 1.6 | 1.72047 / 34.7 | element 17 |
| 29 | 2329.439 | 17.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -2.0045E-06 | -1.32033E-09 | -8.45871E-12 | 1.57614E-14 | -2.16397E-17 |
| 22 | 0 | -4.34292E-06 | 5.62945E-10 | -2.8061E-12 | 2.56213E-15 | -2.64844E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34 | mm | 0.136 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 17.05 | mm | 0.0682 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.47 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
