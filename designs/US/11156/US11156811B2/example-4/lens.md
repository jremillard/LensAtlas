# Zoom lens, 21 elements, 27.99 to 270 mm, f/4.12 to 6.49

- lens: US11156811B2/example-4
- source: US11156811B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 27.99 to 270
- f_number: 4.12 to 6.49
- half_field_deg: 35.27 to 4.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
21 elements and 2 aspheric surfaces. The focal length is 27.99 to 270 mm at f/4.12 to 6.49, with a
half field of 35.27 to 4.58 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d14 | d25 | d30 | d33 | d36 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 27.99 | 4.12 | 35.27 | 1.13 | 25.1 | 11.37 | 5.53 | 14.42 | 13.41 |
| 2 | 90 | 5.4 | 13.52 | 37.33 | 11.71 | 3.81 | 4.11 | 15.83 | 44.92 |
| 3 | 270 | 6.49 | 4.58 | 75.91 | 3.08 | 1 | 1.51 | 18.43 | 62.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 160.221 | 1.9 | 1.95375 / 32.3 | element 1 |
| 2 | 93.202 | 7.24 | 1.497 / 81.5 | element 2 |
| 3 | -355.244 | 0.15 | air |  |
| 4 | 67.493 | 5.57 | 1.497 / 81.5 | element 3 |
| 5 | 207.841 | d5 | air |  |
| 6 | 263.549 | 1.27 | 1.83481 / 42.7 | element 4 |
| 7 | 22.022 | 4.85 | air |  |
| 8 | -107.08 | 1.15 | 1.7725 / 49.6 | element 5 |
| 9 | 34.045 | 2.35 | 2.00069 / 25.5 | element 6 |
| 10 | 72.851 | 0.2 | air |  |
| 11 | 35.458 | 3.47 | 1.85478 / 24.8 | element 7 |
| 12 | -679.829 | 1.93 | air |  |
| 13 | -43.27 | 1.05 | 1.804 / 46.6 | element 8 |
| 14 | 195.764 | d14 | air |  |
| 15 | infinity | 0.2 | air | stop |
| 16 | 69.306 | 2.8 | 1.83481 / 42.7 | element 9 |
| 17 | -74.038 | 0.15 | air |  |
| 18 | 31.94 | 4.6 | 1.497 / 81.5 | element 10 |
| 19 | -33.745 | 0.85 | 2.001 / 29.1 | element 11 |
| 20 | -99.038 | 1 | air |  |
| 21 | 867.877 | 0.8 | 2.001 / 29.1 | element 12 |
| 22 | 49.128 | 2.28 | air |  |
| 23 | -39.363 | 0.8 | 1.48749 / 70.2 | element 13 |
| 24 | 43.763 | 2.65 | 2.00069 / 25.5 | element 14 |
| 25 | -3496.878 | d25 | air |  |
| 26 | 37.033 | 5.49 | 1.58313 / 59.4 | element 15, asphere |
| 27 | -34.575 | 0.16 | air | asphere |
| 28 | -257.276 | 1.24 | 2.00069 / 25.5 | element 16 |
| 29 | 42.403 | 6.48 | 1.48749 / 70.2 | element 17 |
| 30 | -29.489 | d30 | air |  |
| 31 | 115.205 | 2.12 | 1.89286 / 20.4 | element 18 |
| 32 | -2834.309 | 0.9 | 1.83481 / 42.7 | element 19 |
| 33 | 41.143 | d33 | air |  |
| 34 | -62.297 | 1.5 | 1.91082 / 35.3 | element 20 |
| 35 | 28.301 | 7.93 | 1.78472 / 25.7 | element 21 |
| 36 | -137.17 | d36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 26 | 0 | -1.26782E-05 | 5.43225E-10 | 2.59098E-10 | -1.99055E-12 | 7.81368E-15 |
| 27 | 0 | 1.58893E-05 | -1.36496E-08 | 2.24824E-10 | -1.69414E-12 | 7.40113E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 27.99 | mm | 0.112 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.41 | mm | 0.0536 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.27 deg, position 1 | 19.8 | mm | 0.396 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 90 | mm | 0.36 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 44.92 | mm | 0.18 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.52 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 270 | mm | 1.08 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 62.97 | mm | 0.252 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.58 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 18.0577), `ih_2` (calculated 22.5114), `ih_3` (calculated
  22.4749): the printed height is that without distortion.
