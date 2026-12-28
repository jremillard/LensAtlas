# Zoom lens, 18 elements, 28.9 to 67.9 mm, f/2.05 to 2.06

- lens: US10663703B2/data-1
- source: US10663703B2
- example: Numerical Data 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 67.9
- f_number: 2.05 to 2.06
- half_field_deg: 36.82 to 17.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
18 elements and 5 aspheric surfaces. The focal length is 28.9 to 67.9 mm at f/2.05 to 2.06, with a
half field of 36.82 to 17.67 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 28.9 | 2.05 | 36.82 | 4.2 | 16.62 | 6.11 | 27.79 |
| 2 | 42.99 | 2.05 | 26.72 | 15.98 | 8.94 | 2.56 | 35.08 |
| 3 | 67.9 | 2.06 | 17.67 | 29.54 | 2.27 | 0.95 | 42.63 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 153.129 | 2.1 | 1.8081 / 22.8 | element 1 |
| 2 | 68.126 | 9.2 | 1.72916 / 54.7 | element 2 |
| 3 | 229.651 | 0.15 | air |  |
| 4 | 56.538 | 8.42 | 1.7725 / 49.6 | element 3 |
| 5 | 143.922 | d5 | air |  |
| 6 | 177.309 | 1.5 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 21.05 | 9.92 | air |  |
| 8 | -48.645 | 0.9 | 1.76385 / 48.5 | element 5 |
| 9 | 25.647 | 8.34 | 1.85478 / 24.8 | element 6 |
| 10 | -50.942 | 2.34 | air |  |
| 11 | -31.481 | 5.59 | 1.51742 / 52.4 | element 7 |
| 12 | -18.463 | 1.2 | 1.883 / 40.8 | element 8 |
| 13 | -44.498 | d13 | air | asphere |
| 14 | infinity | 0.3 | air | stop |
| 15 | 65.756 | 4.12 | 1.72916 / 54.7 | element 9 |
| 16 | 371.024 | 0.15 | air |  |
| 17 | 45.665 | 9.76 | 1.804 / 46.6 | element 10 |
| 18 | -76.624 | 3.63 | air | asphere |
| 19 | -51.901 | 1.5 | 1.738 / 32.3 | element 11 |
| 20 | 27.845 | 8.48 | 1.497 / 81.5 | element 12 |
| 21 | 510.252 | d21 | air |  |
| 22 | 39.711 | 7.32 | 1.43875 / 94.7 | element 13 |
| 23 | -174.36 | 0.15 | air |  |
| 24 | 37.228 | 7.09 | 1.59522 / 67.7 | element 14 |
| 25 | -104.496 | 0.3 | air |  |
| 26 | 87.786 | 1.1 | 1.69895 / 30.1 | element 15 |
| 27 | 31.012 | 5.54 | air |  |
| 28 | -1000 | 2 | 1.854 / 40.4 | element 16, asphere |
| 29 | 55.807 | 1.31 | air | asphere |
| 30 | 57.476 | 1.2 | 1.48749 / 70.2 | element 17 |
| 31 | 35.136 | 5.66 | 1.85025 / 30.1 | element 18 |
| 32 | 172.397 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 5.10348E-06 | -4.34457E-09 | 1.37999E-11 | -2.48862E-14 | 2.63278E-17 |
| 13 | 0 | -1.62945E-06 | -1.93301E-09 | -6.21737E-12 | 2.6659E-14 | -4.35899E-17 |
| 18 | 0 | 2.55792E-06 | -1.69292E-09 | -2.2754E-12 | 4.02496E-15 | -2.17151E-18 |
| 28 | 0 | -4.41081E-05 | 1.28044E-07 | -2.10057E-10 | -1.84393E-13 | 8.43712E-16 |
| 29 | 0 | -3.0922E-05 | 1.56402E-07 | -2.8479E-10 | 1.76646E-13 | 2.07899E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 27.79 | mm | 0.111 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.82 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 42.99 | mm | 0.172 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 35.08 | mm | 0.14 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.72 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 42.63 | mm | 0.171 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.67 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 21.1128): the printed height is that without distortion.
