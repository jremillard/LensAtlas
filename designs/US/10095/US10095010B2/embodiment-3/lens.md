# Zoom lens, 18 elements, 8.3 to 99.6 mm, f/2.5 to 3.6

- lens: US10095010B2/embodiment-3
- source: US10095010B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.3 to 99.6
- f_number: 2.5 to 3.6
- half_field_deg: 37.84 to 4.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 18 elements and 4 aspheric surfaces. The focal length is 8.3 to 99.6 mm
at f/2.5 to 3.6, with a half field of 37.84 to 4.25 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d25 | d28 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 8.3 | 2.5 | 37.84 | 0.62 | 30.65 | 12.42 | 1.58 | 9.9 | 0.48 |
| 2 | 44.51 | 3.27 | 9.45 | 21.11 | 10.16 | 1.34 | 11.49 | 8.93 | 2.62 |
| 3 | 99.6 | 3.6 | 4.25 | 29.89 | 1.38 | 2.52 | 11.18 | 10.19 | 0.49 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 129.873 | 1.62 | 1.9165 / 31.6 | element 1 |
| 2 | 40.556 | 7.14 | 1.497 / 81.5 | element 2 |
| 3 | -4541.873 | 0.17 | air |  |
| 4 | 50.167 | 3.92 | 1.497 / 81.5 | element 3 |
| 5 | 379.118 | 0.17 | air |  |
| 6 | 43.475 | 3.67 | 1.76385 / 48.5 | element 4 |
| 7 | 229.615 | d7 | air |  |
| 8 | 344.738 | 0.8 | 1.83481 / 42.7 | element 5 |
| 9 | 11 | 4.2 | air |  |
| 10 | -1131.597 | 0.61 | 1.58313 / 59.5 | element 6, asphere |
| 11 | 27.191 | 3.45 | air | asphere |
| 12 | -13.399 | 0.6 | 1.437 / 95.1 | element 7 |
| 13 | -90.092 | 0.14 | air |  |
| 14 | 89.207 | 1.9 | 1.92286 / 18.9 | element 8 |
| 15 | -61.798 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 16.682 | 4.32 | 1.58313 / 59.4 | element 9, asphere |
| 18 | -65.999 | 3.47 | air | asphere |
| 19 | 838.885 | 0.63 | 1.834 / 37.2 | element 10 |
| 20 | 19.683 | 0.75 | air |  |
| 21 | 29.127 | 3.8 | 1.437 / 95.1 | element 11 |
| 22 | -23.217 | 0.39 | air |  |
| 23 | 19.352 | 0.6 | 1.95375 / 32.3 | element 12 |
| 24 | 13.784 | 3.84 | 1.48749 / 70.2 | element 13 |
| 25 | -84.151 | d25 | air |  |
| 26 | -296.19 | 1.24 | 1.84666 / 23.9 | element 14 |
| 27 | -20.957 | 0.82 | 1.7859 / 44.2 | element 15 |
| 28 | 18.696 | d28 | air |  |
| 29 | 47.411 | 4.05 | 1.48749 / 70.2 | element 16 |
| 30 | -18.173 | 0.73 | 2.00069 / 25.5 | element 17 |
| 31 | -42.42 | d31 | air |  |
| 32 | 62.639 | 3.24 | 1.48749 / 70.2 | element 18 |
| 33 | -28.992 | 6.59 | air |  |
| 34 | infinity | 1.8 | 1.51633 / 64.1 |  |
| 35 | infinity | 6.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 19494.6 | -1.32896E-05 | -6.43513E-07 | 6.18406E-10 |
| 11 | 0.895614 | -5.29842E-05 | -8.12556E-07 | 1.95377E-09 |
| 17 | -1.04648 | 8.71995E-06 | 3.45366E-08 | 1.02665E-10 |
| 18 | -44.0946 | 9.89401E-06 | 5.73134E-08 | -2.15226E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 14.77 | mm | 0.0591 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.84 deg, position 1 | 6.45 | mm | 0.129 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 44.51 | mm | 0.178 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.77 | mm | 0.0591 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.45 deg, position 2 | 7.41 | mm | 0.148 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 99.6 | mm | 0.398 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 14.77 | mm | 0.0591 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.25 deg, position 3 | 7.41 | mm | 0.148 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 5.79234), `ih_2` (calculated 7.66789), `ih_3` (calculated
  7.66381): the printed height is that without distortion.
