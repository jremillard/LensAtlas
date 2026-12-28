# Telephoto lens, 17 elements, 292.5 mm, f/2.91

- lens: US11300763B2/example-2
- source: US11300763B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 292.5
- f_number: 2.91
- half_field_deg: 4.23
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus".
It has 17 elements and one aspheric surface. The focal length is 292.5 mm at f/2.91, with a half
field of 4.23 degrees.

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
- Half field: 4.23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 188.273 | 11.23 | 1.59349 / 67 | element 1, asphere |
| 2 | -503.174 | 94.27 | air |  |
| 3 | 57.957 | 11.11 | 1.43387 / 95.1 | element 2 |
| 4 | -689.601 | 0.2 | air |  |
| 5 | 260.836 | 1.7 | 1.85478 / 24.8 | element 3 |
| 6 | 38.276 | 1.73 | air |  |
| 7 | 39.048 | 8.19 | 1.43387 / 95.1 | element 4 |
| 8 | 135.287 | 7.88 | air |  |
| 9 | 46.526 | 5.01 | 1.89286 / 20.4 | element 5 |
| 10 | 135.378 | 0.3 | air |  |
| 11 | 72.225 | 1.5 | 1.8042 / 46.5 | element 6 |
| 12 | 30.248 | 7.75 | 1.43875 / 94.7 | element 7 |
| 13 | 188.65 | 2 | air |  |
| 14 | infinity | 1.94 | air | stop |
| 15 | 2244.521 | 1.1 | 1.63854 / 55.4 | element 8 |
| 16 | 36.994 | 11.2 | air |  |
| 17 | 115.338 | 3.47 | 1.43875 / 94.7 | element 9 |
| 18 | -76.882 | 1 | air |  |
| 19 | 834.139 | 2.43 | 1.92286 / 20.9 | element 10 |
| 20 | -87.993 | 1.3 | 1.56384 / 60.7 | element 11 |
| 21 | 39.072 | 3.03 | air |  |
| 22 | -73.039 | 1.2 | 1.72916 / 54.7 | element 12 |
| 23 | 70.746 | 2.7 | air |  |
| 24 | 68.806 | 3.09 | 1.51742 / 52.4 | element 13 |
| 25 | -259.482 | 10.02 | air |  |
| 26 | infinity | 2 | 1.51633 / 64.1 |  |
| 27 | infinity | 2 | air |  |
| 28 | 86.337 | 8.7 | 1.6134 / 44.3 | element 14 |
| 29 | -41.712 | 1.7 | 1.43875 / 94.7 | element 15 |
| 30 | 47.34 | 0.75 | air |  |
| 31 | 51.354 | 9.49 | 1.66565 / 35.6 | element 16 |
| 32 | -54.505 | 1.2 | 1.94595 / 18 | element 17 |
| 33 | -624.434 | 52.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.28832E-08 | -1.45196E-12 | 2.18686E-17 | -7.31885E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 292.5 | mm | 1.17 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 52.99 | mm | 0.212 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 4.23 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
