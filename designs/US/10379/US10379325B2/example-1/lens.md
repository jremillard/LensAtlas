# Camera lens, 13 elements, 24.47 mm, f/1.45

- lens: US10379325B2/example-1
- source: US10379325B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.47
- f_number: 1.45
- half_field_deg: 41.48
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including the same". It has 13 elements and 3 aspheric surfaces. The focal length is 24.47 mm at
f/1.45, with a half field of 41.48 degrees.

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
- Half field: 41.48 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.474 | 1.9 | 1.84666 / 23.78 | element 1 |
| 2 | 21.323 | 8.38 | air |  |
| 3 | 112.438 | 2.4 | 1.58313 / 59.46 | element 2, asphere |
| 4 | 28.976 | 13.28 | air | asphere |
| 5 | -32.245 | 1.6 | 1.497 / 81.54 | element 3 |
| 6 | 90.88 | 0.43 | air |  |
| 7 | 99.186 | 7.93 | 1.95375 / 32.32 | element 4 |
| 8 | -39.092 | 0.93 | air |  |
| 9 | -33.367 | 1.6 | 1.76182 / 26.52 | element 5 |
| 10 | -106.855 | 0.15 | air |  |
| 11 | 70.236 | 4.92 | 1.9165 / 31.6 | element 6 |
| 12 | -143.887 | 7.67 | air |  |
| 13 | 54.18 | 6.43 | 1.497 / 81.54 | element 7 |
| 14 | -89.718 | 0.15 | air |  |
| 15 | 71.998 | 6.78 | 1.59522 / 67.74 | element 8 |
| 16 | -42.267 | 1.2 | 1.66565 / 35.64 | element 9 |
| 17 | 34.627 | 4.68 | air |  |
| 18 | infinity | 4.73 | air | stop |
| 19 | -35.422 | 6.39 | 1.497 / 81.54 | element 10 |
| 20 | -16.728 | 1.3 | 1.95375 / 32.32 | element 11 |
| 21 | -58.275 | 0.15 | air | asphere |
| 22 | 10283.105 | 7.19 | 1.59522 / 67.74 | element 12 |
| 23 | -26.692 | 0.15 | air |  |
| 24 | -200.662 | 6.97 | 1.59522 / 67.74 | element 13 |
| 25 | -28.805 | 38.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 5.26433E-05 | -1.9026E-07 | 5.24224E-10 | -8.03466E-13 | 5.94465E-16 |
| 4 | 0 | 5.18369E-05 | -1.736E-07 | 2.61614E-10 | 1.88637E-13 | -8.6718E-16 |
| 21 | 0 | 1.49805E-05 | 6.9134E-09 | -1.43514E-11 | -2.18168E-14 | 6.27236E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.47 | mm | 0.0979 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.4 | mm | 0.154 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.48 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
