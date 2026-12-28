# Zoom lens, 17 elements, 24.69 to 102.08 mm, f/4.12

- lens: US10594944B2/embodiment-1
- source: US10594944B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.69 to 102.08
- f_number: 4.12
- half_field_deg: 41.23 to 11.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 17 elements and 5 aspheric surfaces. The focal length is 24.69 to 102.08
mm at f/4.12, with a half field of 41.23 to 11.97 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d25 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.69 | 4.12 | 41.23 | 2.53 | 21.85 | 2.01 | 11.5 | 38.55 |
| 2 | 49.9 | 4.12 | 23.44 | 18.62 | 9.58 | 7.41 | 6.1 | 48.63 |
| 3 | 102.08 | 4.12 | 11.97 | 35.63 | 2.78 | 11.28 | 2.22 | 62.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 178.434 | 1.8 | 1.84666 / 23.9 | element 1 |
| 2 | 68.215 | 7.84 | 1.72916 / 54.7 | element 2 |
| 3 | 751.188 | 0.15 | air |  |
| 4 | 50.147 | 5.96 | 1.7725 / 49.6 | element 3 |
| 5 | 104.481 | d5 | air |  |
| 6 | 115.979 | 1.6 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 14.222 | 7.07 | air | asphere |
| 8 | -37.011 | 1.1 | 1.91082 / 35.3 | element 5 |
| 9 | 69.605 | 0.15 | air |  |
| 10 | 40.887 | 4.5 | 1.89286 / 20.4 | element 6 |
| 11 | -40.887 | 0.89 | air |  |
| 12 | -25.711 | 1.1 | 1.83481 / 42.7 | element 7 |
| 13 | -73.036 | d13 | air |  |
| 14 | infinity | 0.2 | air |  |
| 15 | 45.063 | 4.2 | 1.59522 / 67.7 | element 8 |
| 16 | -180.813 | 3.15 | air |  |
| 17 | infinity | 0.2 | air | stop |
| 18 | 30.571 | 1.4 | 2.00069 / 25.5 | element 9 |
| 19 | 16.729 | 9.8 | 1.63854 / 55.4 | element 10 |
| 20 | -315.502 | 0.2 | air |  |
| 21 | 47.174 | 4.9 | 1.58313 / 59.4 | element 11, asphere |
| 22 | -62.428 | d22 | air |  |
| 23 | -44.409 | 3.65 | 1.84666 / 23.9 | element 12 |
| 24 | -16.518 | 1 | 1.76802 / 49.2 | element 13 |
| 25 | 37.556 | d25 | air | asphere |
| 26 | 46.372 | 1.3 | 1.8322 / 40.1 | element 14, asphere |
| 27 | 24.151 | 10.5 | 1.53775 / 74.7 | element 15 |
| 28 | -30.802 | 0.2 | air |  |
| 29 | -123.196 | 7.6 | 1.48749 / 70.2 | element 16 |
| 30 | -19.698 | 1.6 | 2.001 / 29.1 | element 17 |
| 31 | -38.489 | d31 | air |  |
| 32 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 33 | infinity | 0.69 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 1.20558E-05 | -6.2832E-08 | 2.64843E-10 | -6.26254E-13 | 7.20141E-16 |
| 7 | 0 | 1.34983E-06 | -1.01881E-07 | 5.74225E-10 | -5.51879E-12 | 1.60555E-14 |
| 21 | 0 | -8.16725E-06 | 7.80825E-09 | 2.82746E-11 | 6.09225E-14 | 2.43222E-16 |
| 25 | 0 | -9.06418E-06 | 2.95444E-09 | 6.99562E-11 | -3.74665E-13 | 0 |
| 26 | 0 | -2.62853E-06 | 1.20172E-08 | -1.53772E-12 | -7.72619E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.69 | mm | 0.0988 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 40.03 | mm | 0.16 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.23 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 49.9 | mm | 0.2 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 50.12 | mm | 0.2 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.44 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 102.08 | mm | 0.408 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 63.88 | mm | 0.256 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.97 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 20.8616), `ih_2` (calculated 22.4671), `ih_3` (calculated
  22.3036): the printed height is that without distortion.
