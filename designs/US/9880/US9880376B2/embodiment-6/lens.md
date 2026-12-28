# Zoom lens, 16 elements, 9.72 to 36.92 mm, f/2.4 to 3.89

- lens: US9880376B2/embodiment-6
- source: US9880376B2
- example: Numerical Embodiment 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.72 to 36.92
- f_number: 2.4 to 3.89
- half_field_deg: 40.8 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 16 elements and 3 aspheric surfaces. The focal length is 9.72 to 36.92
mm at f/2.4 to 3.89, with a half field of 40.8 to 12 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d25 | d29 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.72 | 2.4 | 40.8 | 0.89 | 22.2 | 2.01 | 2 | 4.98 |
| 2 | 18.49 | 3.23 | 24.3 | 7.78 | 8.69 | 4.93 | 6.7 | 4 |
| 3 | 36.92 | 3.89 | 12 | 26.98 | 3.27 | 5.65 | 11.28 | 4.29 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.193 | 1.4 | 2.00069 / 25.5 | element 1 |
| 2 | 47.392 | 2.52 | 1.497 / 81.5 | element 2 |
| 3 | 109.856 | 0.17 | air |  |
| 4 | 38.294 | 4 | 1.497 / 81.5 | element 3 |
| 5 | 331.033 | d5 | air |  |
| 6 | 631.611 | 0.79 | 2.0033 / 28.3 | element 4 |
| 7 | 11.601 | 4.61 | air |  |
| 8 | -24.385 | 0.71 | 1.53775 / 74.7 | element 5 |
| 9 | 34.914 | 0.31 | air |  |
| 10 | 24.629 | 2.42 | 1.95906 / 17.5 | element 6 |
| 11 | -963.25 | d11 | air |  |
| 12 | infinity | 2.72 | air | stop |
| 13 | 14.084 | 2.69 | 1.883 / 40.8 | element 7, asphere |
| 14 | 141.55 | 2.89 | air | asphere |
| 15 | 35.983 | 0.63 | 1.84666 / 23.8 | element 8 |
| 16 | 11.001 | 0.81 | air |  |
| 17 | 13.593 | 2.85 | 1.56907 / 71.3 | element 9 |
| 18 | -23.624 | 0.18 | air |  |
| 19 | -40.946 | 0.75 | 1.54814 / 45.8 | element 10 |
| 20 | 18.323 | 0.61 | air |  |
| 21 | 69.056 | 1.24 | 1.883 / 40.8 | element 11, asphere |
| 22 | 202.744 | 1.51 | air |  |
| 23 | 18.844 | 2.99 | 1.56907 / 71.3 | element 12 |
| 24 | -11.886 | 0.74 | 1.744 / 44.8 | element 13 |
| 25 | -28.652 | d25 | air |  |
| 26 | -104.517 | 0.75 | 1.744 / 44.8 | element 14 |
| 27 | 20.89 | 2.67 | air |  |
| 28 | 87.83 | 0.88 | 1.95906 / 17.5 | element 15 |
| 29 | 180.104 | d29 | air |  |
| 30 | 21.402 | 2.13 | 1.59282 / 68.6 | element 16 |
| 31 | 69.451 | d31 | air |  |
| 32 | infinity | 3.8 | 1.51633 / 64.1 |  |
| 33 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0.253248 | -2.53982E-05 | -1.06214E-07 | -3.09056E-09 |
| 14 | 210.348 | 1.67348E-05 | -8.65891E-08 | -3.32223E-09 |
| 21 | -63.9018 | -8.25182E-06 | 3.65207E-08 | -7.72772E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.72 | mm | 0.0389 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.49 | mm | 0.034 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.8 deg, position 1 | 6.8 | mm | 0.136 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 18.49 | mm | 0.074 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.51 | mm | 0.03 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.3 deg, position 2 | 8 | mm | 0.16 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 36.92 | mm | 0.148 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.8 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.0 deg, position 3 | 8 | mm | 0.16 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_2` (calculated 7.54111): printed BF is d31/d27 + plate/n + last spacing as
  in the table; paraxial focus differs slightly at this zoom position (rounded data).
