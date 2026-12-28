# Zoom lens, 16 elements, 13.31 to 17.29 mm, f/2.57 to 2.6

- lens: US11513307B2/embodiment-2
- source: US11513307B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13.31 to 17.29
- f_number: 2.57 to 2.6
- half_field_deg: 45.5 to 38.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Projection lens and projection display
apparatus using the same". It has 16 elements and 2 aspheric surfaces. The focal length is 13.31 to
17.29 mm at f/2.57 to 2.6, with a half field of 45.5 to 38.07 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d11 | d13 | d15 | d16 | d19 | d22 | d27 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 13.31 | 2.57 | 45.5 | 79.56 | 4.98 | 19.11 | 12.89 | 2.5 | 3.01 | 2 |
| 2 | 15.45 | 2.6 | 41.23 | 60 | 11.93 | 25.81 | 9.39 | 2.54 | 3.48 | 10.91 |
| 3 | 17.29 | 2.6 | 38.07 | 42.94 | 20.62 | 32.01 | 3.87 | 4.57 | 2.2 | 17.84 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 330.256 | 5 | 1.6516 / 58.5 | element 1, asphere |
| 2 | 55.262 | 27.84 | air |  |
| 3 | 84.396 | 3 | 1.83481 / 42.7 | element 2, asphere |
| 4 | 36.392 | 15.53 | air |  |
| 5 | -58.066 | 2 | 1.43875 / 94.7 | element 3 |
| 6 | 49.389 | 14.43 | air |  |
| 7 | -112.104 | 2 | 1.7725 / 49.6 | element 4 |
| 8 | 554.177 | 4 | air |  |
| 9 | 95.914 | 2.3 | 1.92286 / 20.9 | element 5 |
| 10 | 59.911 | 11.71 | 1.60342 / 38 | element 6 |
| 11 | -52.551 | d11 | air |  |
| 12 | 71.75 | 2.75 | 1.58913 / 61.1 | element 7 |
| 13 | 139.42 | d13 | air |  |
| 14 | 82.451 | 2.78 | 1.80518 / 25.5 | element 8 |
| 15 | 727.084 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 97.753 | 3.33 | 1.51633 / 64.1 | element 9 |
| 18 | -56.305 | 1.3 | 1.90366 / 31.3 | element 10 |
| 19 | -110.664 | d19 | air |  |
| 20 | -161.174 | 1.2 | 1.90366 / 31.3 | element 11 |
| 21 | 29.682 | 4.9 | 1.51633 / 64.1 | element 12 |
| 22 | -53.464 | d22 | air |  |
| 23 | -26.413 | 1.3 | 1.90366 / 31.3 | element 13 |
| 24 | 86.88 | 4.7 | 1.51633 / 64.1 | element 14 |
| 25 | -40.873 | 1 | air |  |
| 26 | 195.67 | 9.13 | 1.497 / 81.5 | element 15 |
| 27 | -31.111 | d27 | air |  |
| 28 | 101.853 | 4.34 | 1.8081 / 22.8 | element 16 |
| 29 | -167.363 | 5 | air |  |
| 30 | infinity | 37 | 1.51633 / 64.1 |  |
| 31 | infinity | 4 | air |  |
| 32 | infinity | 19.5 | 1.80518 / 25.4 |  |
| 33 | infinity | 5.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.45572E-06 | -1.02519E-09 | 5.16476E-13 | -1.44875E-16 | 2.07693E-20 |
| 3 | 0 | -3.54628E-06 | 1.89251E-09 | -2.53514E-12 | 2.5244E-15 | -9.46913E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.31 | mm | 0.0532 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 49.82 | mm | 0.199 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.5 deg, position 1 | 13.54 | mm | 0.271 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 15.45 | mm | 0.0618 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 49.8 | mm | 0.199 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 41.23 deg, position 2 | 13.54 | mm | 0.271 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 17.29 | mm | 0.0692 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 49.79 | mm | 0.199 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 38.07 deg, position 3 | 13.54 | mm | 0.271 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
