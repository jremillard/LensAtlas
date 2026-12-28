# Zoom lens, 17 elements, 24.72 to 166.47 mm, f/4.12

- lens: US11099365B2/embodiment-2
- source: US11099365B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 166.47
- f_number: 4.12
- half_field_deg: 37.29 to 7.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
17 elements and 4 aspheric surfaces. The focal length is 24.72 to 166.47 mm at f/4.12, with a half
field of 37.29 to 7.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d22 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4.12 | 37.29 | 0.56 | 46.48 | 34.05 | 2.74 | 24.07 | 0.49 |
| 2 | 99.78 | 4.12 | 12.23 | 32.07 | 14.98 | 2.41 | 12.86 | 41.26 | 4.82 |
| 3 | 166.47 | 4.12 | 7.4 | 45.57 | 1.48 | 1.49 | 16.64 | 37.99 | 5.24 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 276.814 | 2.52 | 1.91082 / 35.3 | element 1 |
| 2 | 62.102 | 11.07 | 1.59522 / 67.7 | element 2 |
| 3 | -765.084 | 0.2 | air |  |
| 4 | 65.832 | 6.95 | 1.7725 / 49.6 | element 3 |
| 5 | 601.398 | d5 | air |  |
| 6 | 745.229 | 1.61 | 1.88202 / 37.2 | element 4, asphere |
| 7 | 28.425 | 12.46 | air | asphere |
| 8 | -37.137 | 1.2 | 1.6968 / 55.5 | element 5 |
| 9 | 119.599 | 2.72 | air |  |
| 10 | 116.477 | 3.2 | 2.00272 / 19.3 | element 6 |
| 11 | -155.767 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 30.634 | 10.17 | 1.58313 / 59.4 | element 7, asphere |
| 14 | infinity | 0.43 | air | asphere |
| 15 | 109.37 | 2.48 | 1.59522 / 67.7 | element 8 |
| 16 | 34.12 | 5.12 | air |  |
| 17 | 44.243 | 1.66 | 1.85478 / 24.8 | element 9 |
| 18 | 25.908 | 9.85 | 1.497 / 81.5 | element 10 |
| 19 | -60.926 | 0.58 | air |  |
| 20 | 53.513 | 1.91 | 1.85478 / 24.8 | element 11 |
| 21 | 32.69 | 5.42 | 1.6935 / 53.2 | element 12 |
| 22 | -920.851 | d22 | air |  |
| 23 | -182.869 | 3.27 | 1.95906 / 17.5 | element 13 |
| 24 | -42.349 | 1.15 | 1.83481 / 42.7 | element 14 |
| 25 | 38.429 | d25 | air |  |
| 26 | 80.892 | 9.97 | 1.51823 / 58.9 | element 15 |
| 27 | -49.368 | d27 | air |  |
| 28 | 121.097 | 8.94 | 1.48749 / 70.2 | element 16 |
| 29 | -38.242 | 1.44 | 2.001 / 29.1 | element 17 |
| 30 | 323.181 | 18.68 | air |  |
| 31 | infinity | 5 | 1.51633 / 64.1 |  |
| 32 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -4.14167E-07 | 5.90722E-09 | -3.70354E-12 | 0 |
| 7 | 0.761646 | -5.73616E-06 | -2.5081E-09 | -2.37233E-12 | 1.04964E-14 |
| 13 | -2.24431 | 8.16203E-06 | -2.06412E-09 | 6.13154E-12 | 0 |
| 14 | 215087000 | 3.88144E-06 | -9.79489E-10 | 4.97163E-12 | -2.56355E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 23.98 | mm | 0.0959 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.29 deg, position 1 | 18.82 | mm | 0.376 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 99.78 | mm | 0.399 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 23.98 | mm | 0.0959 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.23 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 166.47 | mm | 0.666 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 23.98 | mm | 0.0959 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.4 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 16.6749), `ih_2` (calculated 22.3801), `ih_3` (calculated
  22.6175): the printed height is that without distortion.
