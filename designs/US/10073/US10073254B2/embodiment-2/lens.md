# Zoom lens, 15 elements, 4.43 to 6.32 mm, f/3.39 to 3.78

- lens: US10073254B2/embodiment-2
- source: US10073254B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.43 to 6.32
- f_number: 3.39 to 3.78
- half_field_deg: 36.31 to 30.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 15 elements and 4 aspheric surfaces. The focal length is 4.43 to 6.32 mm
at f/3.39 to 3.78, with a half field of 36.31 to 30.48 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d13 | d23 | d26 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.43 | 3.39 | 36.31 | 0.46 | 26.09 | 1.85 | 2.22 | 7.32 |
| 2 | 10.02 | 4.38 | 21.15 | 6.64 | 13.24 | 2.31 | 3.97 | 13.43 |
| 3 | 170 | 7.1 | 1.31 | 31.71 | 0.98 | 5.96 | 20.7 | 2.74 |
| 4 | 69.97 | 5.64 | 3.17 | 28.22 | 2.91 | 5.99 | 5.18 | 17.88 |
| 5 | 6.32 | 3.78 | 30.48 | 2.11 | 18.88 | 2.15 | 2.53 | 9.73 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.984 | 0.9 | 1.91082 / 35.3 | element 1 |
| 2 | 27.552 | 3.6 | 1.497 / 81.5 | element 2 |
| 3 | 226.851 | 0.05 | air |  |
| 4 | 31.74 | 2.45 | 1.497 / 81.5 | element 3 |
| 5 | 94.559 | 0.05 | air |  |
| 6 | 36.744 | 2.3 | 1.59282 / 68.6 | element 4 |
| 7 | 193.807 | d7 | air |  |
| 8 | 375.862 | 0.45 | 1.83481 / 42.7 | element 5 |
| 9 | 5.904 | 3.39 | air |  |
| 10 | -19.024 | 0.35 | 1.804 / 46.6 | element 6 |
| 11 | 19.024 | 0.05 | air |  |
| 12 | 12.082 | 1.68 | 1.92286 / 18.9 | element 7 |
| 13 | 162.609 | d13 | air |  |
| 14 | infinity | -0.6 | air |  |
| 15 | 6.985 | 1.97 | 1.4971 / 81.6 | element 8, asphere |
| 16 | 69.69 | 1.34 | air | asphere |
| 17 | infinity | 0.76 | air | stop |
| 18 | 8.627 | 1 | 1.48749 / 70.2 | element 9 |
| 19 | 10.053 | 0.3 | 1.91082 / 35.3 | element 10 |
| 20 | 5.371 | 0.35 | air |  |
| 21 | 7.177 | 2 | 1.4971 / 81.6 | element 11 |
| 22 | -35.927 | 0.1 | air | asphere |
| 23 | infinity | d23 | air |  |
| 24 | -16.323 | 0.4 | 1.48749 / 70.2 | element 12 |
| 25 | 6.759 | 0.95 | 1.51742 / 52.4 | element 13 |
| 26 | 21.069 | d26 | air |  |
| 27 | 14.928 | 3.6 | 1.55332 / 71.7 | element 14, asphere |
| 28 | -15.143 | 0.5 | 1.95906 / 17.5 | element 15 |
| 29 | -20.347 | d29 | air |  |
| 30 | infinity | 1 | 1.51633 / 64.1 |  |
| 31 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0.53626 | -4.20954E-04 | -1.15764E-05 | 3.04832E-07 |
| 16 | 0 | -7.50382E-05 | -8.35378E-07 | 7.0062E-07 |
| 22 | 0 | 1.09347E-04 | -1.66941E-05 | 0 |
| 27 | -0.788281 | -1.85108E-05 | 8.76221E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.43 | mm | 0.0177 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.98 | mm | 0.0359 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 10.02 | mm | 0.0401 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.09 | mm | 0.0604 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 170 | mm | 0.68 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.4 | mm | 0.085 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 69.97 | mm | 0.28 | printed | TABLE-US-00002 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 19.54 | mm | 0.0782 | printed | TABLE-US-00002 or the text next to it |
| f_5 | focal length | position 5 | 6.32 | mm | 0.0253 | printed | TABLE-US-00002 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 11.39 | mm | 0.0456 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
