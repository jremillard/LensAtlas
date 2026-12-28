# Zoom lens, 21 elements, 24.72 to 200 mm, f/4.12 to 6.41

- lens: US12572002B2/data-4
- source: US12572002B2
- example: Numerical Data 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 200
- f_number: 4.12 to 6.41
- half_field_deg: 37.55 to 6.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 21 elements and 2 aspheric surfaces. The focal length is 24.72 to 200 mm
at f/4.12 to 6.41, with a half field of 37.55 to 6.17 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d24 | d37 |
|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4.12 | 37.55 | 1.31 | 22.18 | 8.72 | 14.77 |
| 2 | 70.34 | 5.66 | 17.1 | 27.34 | 10.46 | 3.99 | 40.58 |
| 3 | 200 | 6.41 | 6.17 | 54.98 | 2.35 | 1.5 | 55.81 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 128.115 | 1.85 | 1.90366 / 31.3 | element 1 |
| 2 | 67.85 | 8.48 | 1.497 / 81.5 | element 2 |
| 3 | -848.648 | 0.15 | air |  |
| 4 | 69.496 | 6.47 | 1.618 / 63.4 | element 3 |
| 5 | 734.01 | d5 | air |  |
| 6 | 226.907 | 1.28 | 1.8515 / 40.8 | element 4 |
| 7 | 20.526 | 4.75 | air |  |
| 8 | -55.725 | 1.09 | 1.8515 / 40.8 | element 5 |
| 9 | 45.678 | 0.47 | air |  |
| 10 | 35.586 | 4.47 | 1.92286 / 20.9 | element 6 |
| 11 | -62.908 | 0.83 | air |  |
| 12 | -32.549 | 1.03 | 1.7725 / 49.6 | element 7 |
| 13 | 905.3 | d13 | air |  |
| 14 | infinity | 0.35 | air | stop |
| 15 | 27.258 | 2.94 | 1.76182 / 26.5 | element 8 |
| 16 | -610.228 | 0.15 | air |  |
| 17 | 19.523 | 3.46 | 1.58144 / 40.8 | element 9 |
| 18 | -2584.417 | 0.82 | 2.001 / 29.1 | element 10 |
| 19 | 20.598 | 3.14 | air |  |
| 20 | 35.168 | 0.8 | 2.00069 / 25.5 | element 11 |
| 21 | 18.654 | 4.41 | 1.72 / 43.7 | element 12 |
| 22 | -62.705 | 2.28 | air |  |
| 23 | -25.704 | 0.8 | 2.001 / 29.1 | element 13 |
| 24 | -155.056 | d24 | air |  |
| 25 | 46.862 | 2.35 | 1.5311 / 55.9 | element 14, asphere |
| 26 | 236.522 | 1.47 | air | asphere |
| 27 | -170.78 | 1.25 | 1.85478 / 24.8 | element 15 |
| 28 | 168.818 | 5.25 | 1.59282 / 68.6 | element 16 |
| 29 | -26.654 | 0.15 | air |  |
| 30 | 45.782 | 5.87 | 1.497 / 81.5 | element 17 |
| 31 | -44.943 | 3.73 | air |  |
| 32 | 93.76 | 1.77 | 1.80518 / 25.4 | element 18 |
| 33 | 295.34 | 1.1 | 1.63854 / 55.4 | element 19 |
| 34 | 23.67 | 15.54 | air |  |
| 35 | -49.488 | 1.28 | 1.83481 / 42.7 | element 20 |
| 36 | 46.339 | 5.24 | 1.84666 / 23.8 | element 21 |
| 37 | -108.89 | d37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 25 | 0 | -5.38146E-06 | -1.99278E-07 | 1.59495E-09 | -1.74446E-11 | 5.35029E-14 |
| 26 | 0 | 2.56829E-05 | -1.8811E-07 | 8.93504E-10 | -9.70722E-12 | 2.66029E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.77 | mm | 0.0591 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.55 deg, position 1 | 19 | mm | 0.38 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 70.34 | mm | 0.281 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.58 | mm | 0.162 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.1 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 200 | mm | 0.8 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.81 | mm | 0.223 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.17 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 16.9847), `ih_2` (calculated 22.9988), `ih_3` (calculated
  22.8806): the printed height is that without distortion.
