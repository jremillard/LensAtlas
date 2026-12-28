# Telephoto lens, 20 elements, 489.84 mm, f/4.12

- lens: US11300763B2/example-4
- source: US11300763B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 489.84
- f_number: 4.12
- half_field_deg: 2.53
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus".
It has 20 elements and one aspheric surface. The focal length is 489.84 mm at f/4.12, with a half
field of 2.53 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 18 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.53 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 219.655 | 10.73 | 1.618 / 63.4 | element 1, asphere |
| 2 | -3012.869 | 163.5 | air |  |
| 3 | 59.914 | 10.02 | 1.43387 / 95.1 | element 2 |
| 4 | 4865.272 | 0.2 | air |  |
| 5 | 589.841 | 1.8 | 1.85478 / 24.8 | element 3 |
| 6 | 47.637 | 0.2 | air |  |
| 7 | 47.187 | 8.26 | 1.43387 / 95.1 | element 4 |
| 8 | 298.427 | 21.03 | air |  |
| 9 | 46.798 | 5.01 | 1.89286 / 20.4 | element 5 |
| 10 | 165.35 | 0.3 | air |  |
| 11 | 115.172 | 1.5 | 1.8042 / 46.5 | element 6 |
| 12 | 30.444 | 6.97 | 1.43875 / 94.7 | element 7 |
| 13 | 136.906 | 2 | air |  |
| 14 | 806.974 | 1.2 | 1.83481 / 42.7 | element 8 |
| 15 | 57.417 | 15.24 | air |  |
| 16 | 150.735 | 3 | 1.43875 / 94.7 | element 9 |
| 17 | -116.306 | 2 | air |  |
| 18 | infinity | 4.8 | air | stop |
| 19 | 111.695 | 3.63 | 1.8 / 29.8 | element 10 |
| 20 | -77.218 | 1.3 | 1.6968 / 55.5 | element 11 |
| 21 | 46.019 | 2.84 | air |  |
| 22 | -83.07 | 1.2 | 1.72916 / 54.7 | element 12 |
| 23 | 124.163 | 5.23 | air |  |
| 24 | 36.314 | 4.53 | 1.54814 / 45.8 | element 13 |
| 25 | 604.977 | 2.18 | air |  |
| 26 | infinity | 2 | 1.51633 / 64.1 |  |
| 27 | infinity | 16.44 | air |  |
| 28 | 132.934 | 4.41 | 1.6134 / 44.3 | element 14 |
| 29 | -64.251 | 1.2 | 1.59522 / 67.7 | element 15 |
| 30 | 28.401 | 0.2 | air |  |
| 31 | 28.442 | 12.13 | 1.66565 / 35.6 | element 16 |
| 32 | -31.162 | 1.2 | 1.94595 / 18 | element 17 |
| 33 | -156.312 | 2.51 | air |  |
| 34 | -45.608 | 1.4 | 1.43875 / 94.7 | element 18 |
| 35 | 98.837 | 4.97 | 1.66565 / 35.6 | element 19 |
| 36 | -71.558 | 2.68 | air |  |
| 37 | -32 | 1.6 | 1.497 / 81.6 | element 20 |
| 38 | -61.495 | 55.61 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -8.027E-09 | -1.86355E-13 | 2.89947E-18 | -7.42167E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 489.84 | mm | 1.96 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 55.61 | mm | 0.245 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.53 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
