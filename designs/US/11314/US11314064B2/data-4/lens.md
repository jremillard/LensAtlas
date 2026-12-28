# Zoom lens, 18 elements, 24.72 to 102 mm, f/4.12

- lens: US11314064B2/data-4
- source: US11314064B2
- example: Numerical Data 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 102
- f_number: 4.12
- half_field_deg: 41.19 to 11.98
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
18 elements and 3 aspheric surfaces. The focal length is 24.72 to 102 mm at f/4.12, with a half
field of 41.19 to 11.98 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d22 | d27 | d29 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4.12 | 41.19 | 0.8 | 26.96 | 7.9 | 6.2 | 6.51 | 18.51 |
| 2 | 53.96 | 4.12 | 21.85 | 23.06 | 12.42 | 4.36 | 3.16 | 9.93 | 32.77 |
| 3 | 102 | 4.12 | 11.98 | 41.96 | 2.4 | 3.25 | 1.5 | 11.69 | 43.74 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 180.824 | 2.1 | 1.80809 / 22.8 | element 1 |
| 2 | 85.891 | 5.95 | 1.7725 / 49.6 | element 2 |
| 3 | 376.338 | 0.15 | air |  |
| 4 | 57.75 | 5.66 | 1.72916 / 54.7 | element 3 |
| 5 | 121.459 | d5 | air |  |
| 6 | 107.116 | 1.35 | 1.883 / 40.8 | element 4 |
| 7 | 18.976 | 9.66 | air |  |
| 8 | -74.468 | 1.3 | 1.53775 / 74.7 | element 5 |
| 9 | 22.631 | 4.3 | 1.85478 / 24.8 | element 6 |
| 10 | 52.54 | 2.08 | air |  |
| 11 | 61.952 | 2.28 | 1.883 / 40.8 | element 7 |
| 12 | 205.264 | d12 | air |  |
| 13 | infinity | 0.4 | air | stop |
| 14 | 63.944 | 2.58 | 1.883 / 40.8 | element 8 |
| 15 | 242.963 | 0.15 | air |  |
| 16 | 32.864 | 5.51 | 1.497 / 81.5 | element 9 |
| 17 | -26.177 | 1.4 | 1.95375 / 32.3 | element 10 |
| 18 | -152.899 | 1.26 | air |  |
| 19 | -254.605 | 1.2 | 1.76802 / 49.2 | element 11, asphere |
| 20 | 65 | 0 | air |  |
| 21 | 65 | 1.63 | 1.76182 / 26.5 | element 12 |
| 22 | 336.267 | d22 | air |  |
| 23 | 35.515 | 5.72 | 1.497 / 81.5 | element 13 |
| 24 | -32.768 | 0.15 | air |  |
| 25 | 92.018 | 3.02 | 1.497 / 81.5 | element 14 |
| 26 | -47.866 | 1.2 | 1.854 / 40.4 | element 15 |
| 27 | -69.489 | d27 | air | asphere |
| 28 | 39.516 | 0.88 | 1.95375 / 32.3 | element 16 |
| 29 | 19.94 | d29 | air |  |
| 30 | 32.993 | 4.92 | 1.69895 / 30.1 | element 17 |
| 31 | 112.565 | 1.7 | 1.55332 / 71.7 | element 18 |
| 32 | 21.166 | d32 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 19 | 0 | 8.46983E-07 | -2.67211E-09 | 2.35466E-10 | -2.95314E-12 | 1.05704E-14 |
| 27 | 0 | 2.1503E-05 | -1.26345E-08 | 1.98666E-10 | -1.31987E-12 | 3.82284E-15 |
| 32 | 0 | -2.40648E-05 | -1.36335E-09 | -6.57029E-11 | 1.11094E-13 | -4.19164E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.51 | mm | 0.074 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.19 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 53.96 | mm | 0.216 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 32.77 | mm | 0.131 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.85 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.74 | mm | 0.175 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.98 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants.
- **Doubtful values** `ih_1` (calculated 21.0611), `ih_2` (calculated 22.215), `ih_3` (calculated
  22.1977): the printed height is that without distortion.
