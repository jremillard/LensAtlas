# Camera lens, 15 elements, 51.1 mm, f/1.25

- lens: US10838201B2/data-2
- source: US10838201B2
- example: Numerical Data 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.1
- f_number: 1.25
- half_field_deg: 22.95
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus".
It has 15 elements and 3 aspheric surfaces. The focal length is 51.1 mm at f/1.25, with a half field
of 22.95 degrees.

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
- Half field: 22.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.11 | 9.67 | 1.804 / 46.58 | element 1, asphere |
| 2 | -68.243 | 1.64 | 1.68893 / 31.07 | element 2 |
| 3 | 52.862 | 0.2 | air |  |
| 4 | 42.184 | 7.47 | 2.001 / 29.13 | element 3 |
| 5 | 2510.576 | 0.7 | air |  |
| 6 | 99.979 | 1.6 | 1.65412 / 39.68 | element 4 |
| 7 | 24.508 | 7.45 | air |  |
| 8 | -101.919 | 1.34 | 1.66565 / 35.64 | element 5 |
| 9 | 34.799 | 5.56 | 1.95375 / 32.32 | element 6 |
| 10 | 516.053 | 2.44 | air |  |
| 11 | infinity | 2.58 | air | stop |
| 12 | -1398.232 | 10.02 | 1.497 / 81.54 | element 7 |
| 13 | -20.985 | 1.29 | 1.738 / 32.26 | element 8 |
| 14 | 251.143 | 0.44 | air |  |
| 15 | 87.566 | 7.29 | 1.76385 / 48.51 | element 9 |
| 16 | -43.447 | 1.28 | 1.66565 / 35.64 | element 10 |
| 17 | 105.692 | 1.79 | air |  |
| 18 | 161.695 | 7.96 | 1.883 / 40.8 | element 11, asphere |
| 19 | -42.423 | 1.95 | air |  |
| 20 | 54.474 | 8.77 | 1.883 / 40.8 | element 12 |
| 21 | -60.531 | 1.54 | 1.59551 / 39.24 | element 13 |
| 22 | 40.56 | 7.14 | air |  |
| 23 | -58.17 | 1.21 | 1.673 / 38.15 | element 14 |
| 24 | 105.985 | 5.08 | 1.804 / 46.58 | element 15 |
| 25 | -216.191 | 14.6 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.44652E-06 | -1.02693E-09 | 1.91678E-12 | -3.07794E-15 | 2.00476E-18 |
| 18 | 0 | -2.17027E-06 | 4.00496E-09 | -1.90948E-11 | 4.86536E-14 | -4.89586E-17 |
| 25 | 0 | 3.50064E-06 | -5.9867E-10 | 1.34319E-11 | -2.56798E-14 | 2.5993E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.1 | mm | 0.204 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 14.6 | mm | 0.0584 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.95 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
