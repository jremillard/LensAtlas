# Telephoto lens, 21 elements, 584.73 mm, f/4.12

- lens: US11300763B2/example-6
- source: US11300763B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: telephoto lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 584.73
- f_number: 4.12
- half_field_deg: 2.12
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus".
It has 21 elements and one aspheric surface. The focal length is 584.73 mm at f/4.12, with a half
field of 2.12 degrees.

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
- Half field: 2.12 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 285.093 | 12.55 | 1.59349 / 67 | element 1, asphere |
| 2 | -1479.042 | 190.55 | air |  |
| 3 | 69.072 | 11.87 | 1.43387 / 95.1 | element 2 |
| 4 | 685.012 | 0.2 | air |  |
| 5 | 228.115 | 1.8 | 1.85478 / 24.8 | element 3 |
| 6 | 53.787 | 3.19 | air |  |
| 7 | 54.922 | 9.82 | 1.43387 / 95.1 | element 4 |
| 8 | 244.661 | 12.9 | air |  |
| 9 | 56.988 | 6.15 | 1.89286 / 20.4 | element 5 |
| 10 | 143.41 | 0.3 | air |  |
| 11 | 106.556 | 1.5 | 1.8042 / 46.5 | element 6 |
| 12 | 36.998 | 11.01 | 1.43875 / 94.7 | element 7 |
| 13 | 287.228 | 2 | air |  |
| 14 | infinity | 1.89 | air | stop |
| 15 | 2060.029 | 1.2 | 1.83481 / 42.7 | element 8 |
| 16 | 63.704 | 31.52 | air |  |
| 17 | 288.621 | 3.43 | 1.43875 / 94.7 | element 9 |
| 18 | -91.977 | 4.37 | air |  |
| 19 | 151.454 | 2.98 | 2.00069 / 25.5 | element 10 |
| 20 | -154.501 | 1.3 | 1.72916 / 54.7 | element 11 |
| 21 | 48.458 | 3.45 | air |  |
| 22 | -92.062 | 1.2 | 1.72916 / 54.7 | element 12 |
| 23 | 97.879 | 2.62 | air |  |
| 24 | 74.517 | 3.9 | 1.71736 / 29.5 | element 13 |
| 25 | -99.598 | 0.45 | air |  |
| 26 | -80.109 | 1.2 | 1.92286 / 20.9 | element 14 |
| 27 | -120.673 | 15 | air |  |
| 28 | 125.923 | 6.79 | 1.6134 / 44.3 | element 15 |
| 29 | -32.48 | 1.2 | 1.59522 / 67.7 | element 16 |
| 30 | 49.025 | 0.2 | air |  |
| 31 | 43.296 | 6.42 | 1.66565 / 35.6 | element 17 |
| 32 | -72.016 | 1.2 | 1.94595 / 18 | element 18 |
| 33 | 151.132 | 2 | air |  |
| 34 | infinity | 2 | 1.51633 / 64.1 |  |
| 35 | infinity | 27.4 | air |  |
| 36 | 153.921 | 1.4 | 1.43875 / 94.7 | element 19 |
| 37 | 57.557 | 5.17 | 1.66565 / 35.6 | element 20 |
| 38 | -437.624 | 2.66 | air |  |
| 39 | -60.164 | 1.6 | 1.497 / 81.6 | element 21 |
| 40 | -204.792 | 55.69 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -6.76072E-09 | -8.09258E-14 | 9.85458E-19 | -1.39258E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 584.73 | mm | 2.34 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 55.69 | mm | 0.292 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.12 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
