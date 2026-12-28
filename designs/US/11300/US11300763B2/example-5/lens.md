# Telephoto lens, 20 elements, 489.83 mm, f/4.12

- lens: US11300763B2/example-5
- source: US11300763B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 489.83
- f_number: 4.12
- half_field_deg: 2.53
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus".
It has 20 elements and one aspheric surface. The focal length is 489.83 mm at f/4.12, with a half
field of 2.53 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.53 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 224.322 | 10.73 | 1.617 / 62.8 | element 1, asphere |
| 2 | -2298.79 | 162.69 | air |  |
| 3 | 60.451 | 10.02 | 1.43387 / 95.1 | element 2 |
| 4 | 3457.269 | 0.2 | air |  |
| 5 | 470.68 | 1.8 | 1.85478 / 24.8 | element 3 |
| 6 | 47.276 | 0.43 | air |  |
| 7 | 47.033 | 8.32 | 1.43387 / 95.1 | element 4 |
| 8 | 285.083 | 18.88 | air |  |
| 9 | infinity | 2 | air | stop |
| 10 | 47.188 | 4.96 | 1.89286 / 20.4 | element 5 |
| 11 | 160.551 | 0.3 | air |  |
| 12 | 109.879 | 1.5 | 1.8042 / 46.5 | element 6 |
| 13 | 30.776 | 6.91 | 1.43875 / 94.7 | element 7 |
| 14 | 133.954 | 2 | air |  |
| 15 | 982.964 | 1.2 | 1.83481 / 42.7 | element 8 |
| 16 | 57.866 | 16.29 | air |  |
| 17 | 165.576 | 2.99 | 1.43875 / 94.7 | element 9 |
| 18 | -110.306 | 6.71 | air |  |
| 19 | 114.097 | 3.62 | 1.8 / 29.8 | element 10 |
| 20 | -76.911 | 1.3 | 1.6968 / 55.5 | element 11 |
| 21 | 46.536 | 2.81 | air |  |
| 22 | -84.72 | 1.2 | 1.72916 / 54.7 | element 12 |
| 23 | 121.397 | 4.81 | air |  |
| 24 | 36.775 | 4.45 | 1.54814 / 45.8 | element 13 |
| 25 | 697.08 | 2.15 | air |  |
| 26 | infinity | 2 | 1.51633 / 64.1 |  |
| 27 | infinity | 17.17 | air |  |
| 28 | 130.003 | 4.29 | 1.6134 / 44.3 | element 14 |
| 29 | -68.119 | 1.2 | 1.59522 / 67.7 | element 15 |
| 30 | 28.425 | 0.2 | air |  |
| 31 | 28.46 | 12.04 | 1.66565 / 35.6 | element 16 |
| 32 | -31.688 | 1.2 | 1.94595 / 18 | element 17 |
| 33 | -164.733 | 2.36 | air |  |
| 34 | -45.396 | 1.4 | 1.43875 / 94.7 | element 18 |
| 35 | 99.036 | 5.09 | 1.66565 / 35.6 | element 19 |
| 36 | -68.698 | 2.5 | air |  |
| 37 | -32.793 | 1.6 | 1.497 / 81.6 | element 20 |
| 38 | -65.842 | 55.71 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -8.67032E-09 | -1.93063E-13 | 3.23293E-18 | -7.35981E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 489.83 | mm | 1.96 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 55.71 | mm | 0.245 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.53 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
