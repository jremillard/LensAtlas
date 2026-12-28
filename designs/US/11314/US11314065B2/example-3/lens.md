# Zoom lens, 16 elements, 6.19 to 259.96 mm, f/2.88 to 4.63

- lens: US11314065B2/example-3
- source: US11314065B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.19 to 259.96
- f_number: 2.88 to 4.63
- half_field_deg: 36.1 to 0.98
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
16 elements and 2 aspheric surfaces. The focal length is 6.19 to 259.96 mm at f/2.88 to 4.63, with a
half field of 36.1 to 0.98 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d15 | d21 | d23 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.19 | 2.88 | 36.1 | 1.45 | 63.79 | 16.04 | 3.99 | 4.39 | 15.7 |
| 2 | 42.07 | 4.11 | 6.16 | 45.06 | 20.18 | 1.5 | 1.36 | 11.13 | 26.14 |
| 3 | 259.96 | 4.63 | 0.98 | 63.74 | 1.49 | 1.5 | 0.76 | 33.24 | 4.61 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.713 | 1.27 | 1.8919 / 37.1 | element 1 |
| 2 | 74.283 | 8.05 | 1.43875 / 94.9 | element 2 |
| 3 | -613.897 | 0.17 | air |  |
| 4 | 76.249 | 5.48 | 1.43875 / 94.9 | element 3 |
| 5 | 604.53 | 0.17 | air |  |
| 6 | 60.064 | 6.04 | 1.43875 / 94.9 | element 4 |
| 7 | 303.867 | d7 | air |  |
| 8 | -190.063 | 0.73 | 1.83481 / 42.7 | element 5 |
| 9 | 14.774 | 5.66 | air |  |
| 10 | -38.001 | 2.07 | 1.963 / 24.1 | element 6 |
| 11 | -20.784 | 0.73 | 1.804 / 46.5 | element 7 |
| 12 | 44.104 | 0.55 | air |  |
| 13 | 29.629 | 2.51 | 1.963 / 24.1 | element 8 |
| 14 | 216.592 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 10.649 | 3.11 | 1.55332 / 71.7 | element 9, asphere |
| 17 | -232.295 | 1.97 | air | asphere |
| 18 | 17.694 | 1.15 | 1.8919 / 37.1 | element 10 |
| 19 | 9.263 | 0.89 | air |  |
| 20 | 26.124 | 1.79 | 1.651 / 56.2 | element 11 |
| 21 | 19.188 | d21 | air |  |
| 22 | 21.571 | 2.12 | 1.48749 / 70.2 | element 12 |
| 23 | 26.476 | d23 | air |  |
| 24 | 24.332 | 1.32 | 1.6968 / 55.5 | element 13 |
| 25 | 114.197 | 1.21 | air |  |
| 26 | -18.585 | 0.59 | 1.60342 / 38 | element 14 |
| 27 | 30.13 | 0.17 | air |  |
| 28 | 30.969 | 2.69 | 1.48749 / 70.2 | element 15 |
| 29 | -21.93 | 0.17 | air |  |
| 30 | 53.662 | 1.83 | 1.59522 / 67.7 | element 16 |
| 31 | -38.222 | d31 | air |  |
| 32 | infinity | 0.92 | 1.51633 / 64.1 |  |
| 33 | infinity | 1.69 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 16 | -0.526702 | -6.72646E-06 |
| 17 | 0 | 9.13258E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.19 | mm | 0.0248 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 17.99 | mm | 0.072 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.1 deg, position 1 | 3.93 | mm | 0.0786 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 42.07 | mm | 0.168 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 28.43 | mm | 0.114 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 259.96 | mm | 1.04 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.91 | mm | 0.13 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
