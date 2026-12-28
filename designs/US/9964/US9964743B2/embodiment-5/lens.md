# Zoom lens, 13 elements, 3.7 to 11.23 mm, f/2.4 to 3

- lens: US9964743B2/embodiment-5
- source: US9964743B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 3.7 to 11.23
- f_number: 2.4 to 3
- half_field_deg: 39.02 to 14.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 3 aspheric surfaces. The focal length is 3.7 to 11.23 mm
at f/2.4 to 3, with a half field of 39.02 to 14.96 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d16 | d21 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 3.7 | 2.4 | 39.02 | 0.59 | 59.84 | 13.36 | 11.6 |
| 2 | 48.35 | 5 | 3.55 | 39.51 | 13.21 | 7.04 | 25.63 |
| 3 | 300 | 8 | 0.57 | 49.24 | 0.98 | 33.16 | 2.01 |
| 4 | 11.23 | 3 | 14.96 | 20.05 | 28.31 | 18.43 | 18.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.639 | 1.25 | 2.00069 / 25.5 | element 1 |
| 2 | 52.722 | 6.37 | 1.43875 / 94.9 | element 2 |
| 3 | 235.373 | 0.15 | air |  |
| 4 | 81.729 | 2.9 | 1.497 / 81.5 | element 3 |
| 5 | 169.291 | 0.1 | air |  |
| 6 | 49.225 | 3.88 | 1.497 / 81.5 | element 4 |
| 7 | 112.026 | 0.1 | air |  |
| 8 | 52.778 | 2.98 | 1.59522 / 67.7 | element 5 |
| 9 | 98.951 | d9 | air |  |
| 10 | 51.734 | 0.45 | 2.04976 / 27.1 | element 6 |
| 11 | 9.4 | 5.53 | air |  |
| 12 | -45.393 | 0.4 | 1.91082 / 35.3 | element 7 |
| 13 | 21.681 | 0.12 | air |  |
| 14 | 18.338 | 4.56 | 1.95906 / 17.5 | element 8 |
| 15 | -15.743 | 0.4 | 2.001 / 29.1 | element 9 |
| 16 | 88.03 | d16 | air |  |
| 17 | 18.36 | 2.31 | 1.58313 / 59.4 | element 10, asphere |
| 18 | -32.28 | 0.7 | air | asphere |
| 19 | infinity | 3.4 | air | stop |
| 20 | 229.121 | 0.55 | 1.85478 / 24.8 | element 11 |
| 21 | 26.082 | d21 | air |  |
| 22 | 28.278 | 1.89 | 1.55332 / 71.7 | element 12, asphere |
| 23 | -13.787 | 0.5 | 1.85478 / 24.8 | element 13 |
| 24 | -20.216 | d24 | air |  |
| 25 | infinity | 1.44 | 1.515 / 70 |  |
| 26 | infinity | 3.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | -0.267885 | 1.89521E-05 | -2.11711E-06 | -2.06948E-08 |
| 18 | 3.11262 | 9.08108E-05 | -3.24308E-06 | 0 |
| 22 | 3.39379 | -3.28828E-05 | -7.93695E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.7 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 16.35 | mm | 0.0654 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.02 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 48.35 | mm | 0.193 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 30.38 | mm | 0.122 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.55 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 300 | mm | 1.2 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.76 | mm | 0.15 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 0.57 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |
| f_4 | focal length | position 4 | 11.23 | mm | 0.0449 | printed | TABLE-US-00005 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 23.35 | mm | 0.0934 | printed | TABLE-US-00005 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 14.96 deg, position 4 | 3 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 2.81487): the printed height is that without distortion.
