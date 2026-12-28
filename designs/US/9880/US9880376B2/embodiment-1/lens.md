# Zoom lens, 14 elements, 9.17 to 88.38 mm, f/2.88 to 5.77

- lens: US9880376B2/embodiment-1
- source: US9880376B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.17 to 88.38
- f_number: 2.88 to 5.77
- half_field_deg: 41.5 to 5.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 3 aspheric surfaces. The focal length is 9.17 to 88.38
mm at f/2.88 to 5.77, with a half field of 41.5 to 5.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d23 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 9.17 | 2.88 | 41.5 | 0.65 | 20 | 4.57 | 3.43 |
| 2 | 35.39 | 4.95 | 12.6 | 18.71 | 5.24 | 11.69 | 13.41 |
| 3 | 88.38 | 5.77 | 5.05 | 33.11 | 0.32 | 11.79 | 19.73 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.515 | 1.4 | 1.90366 / 31.3 | element 1 |
| 2 | 33.62 | 4.81 | 1.59522 / 67.7 | element 2 |
| 3 | 213.334 | 0.17 | air |  |
| 4 | 39.55 | 3.95 | 1.59522 / 67.7 | element 3 |
| 5 | 344.053 | d5 | air |  |
| 6 | 428.645 | 0.8 | 1.883 / 40.8 | element 4 |
| 7 | 9.873 | 4.7 | air |  |
| 8 | -27.499 | 0.7 | 1.62299 / 58.2 | element 5 |
| 9 | 37.697 | 0.39 | air |  |
| 10 | 19.346 | 2.11 | 1.95906 / 17.5 | element 6 |
| 11 | 91.549 | 0.65 | 1.83481 / 42.7 | element 7 |
| 12 | 42.465 | d12 | air |  |
| 13 | 9.58 | 2.37 | 1.6935 / 53.2 | element 8, asphere |
| 14 | 493.816 | 1.49 | air | asphere |
| 15 | 27.07 | 0.7 | 1.85478 / 24.8 | element 9 |
| 16 | 8.227 | 0.55 | air |  |
| 17 | 14.036 | 1.17 | 1.91082 / 35.3 | element 10 |
| 18 | 31.141 | 2.86 | air |  |
| 19 | infinity | 5.99 | air | stop |
| 20 | 21.347 | 2.7 | 1.58313 / 59.4 | element 11, asphere |
| 21 | -13.971 | 0.2 | air |  |
| 22 | -14.044 | 0.6 | 1.69895 / 30.1 | element 12 |
| 23 | -43.495 | d23 | air |  |
| 24 | -27.858 | 0.6 | 1.497 / 81.5 | element 13 |
| 25 | 67.925 | d25 | air |  |
| 26 | 15.819 | 3.66 | 1.497 / 81.5 | element 14 |
| 27 | 112.668 | 3.09 | air |  |
| 28 | infinity | 2.39 | 1.51633 / 64.1 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 13 | -0.38087 | -1.93618E-05 |
| 14 | 3798.65 | 7.61748E-06 |
| 20 | -4.6398 | 3.70395E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.17 | mm | 0.0367 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.66 | mm | 0.0226 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.5 deg, position 1 | 6.68 | mm | 0.134 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 35.39 | mm | 0.142 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.66 | mm | 0.0226 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.6 deg, position 2 | 8 | mm | 0.16 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 88.38 | mm | 0.354 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.66 | mm | 0.0442 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.05 deg, position 3 | 8 | mm | 0.16 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `bf_2` (calculated 5.68324), `bf_3` (calculated 5.73325): printed BF is
  d31/d27 + plate/n + last spacing as in the table; paraxial focus differs slightly at this zoom
  position (rounded data).
