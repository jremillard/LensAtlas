# Zoom lens, 13 elements, 4 to 155.31 mm, f/1.65 to 4.9

- lens: US9939620B2/data-3
- source: US9939620B2
- example: Numerical Data 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4 to 155.31
- f_number: 1.65 to 4.9
- half_field_deg: 36.85 to 1.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 3 aspheric surfaces. The focal length is 4 to 155.31 mm
at f/1.65 to 4.9, with a half field of 36.85 to 1.11 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d14 | d21 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 4 | 1.65 | 36.85 | 0.58 | 37.05 | 4.64 | 8.75 |
| 2 | 9.71 | 1.92 | 17.17 | 11.37 | 19.6 | 6.85 | 13.2 |
| 3 | 42.23 | 2.74 | 4.06 | 23.87 | 6.09 | 3.19 | 17.87 |
| 4 | 155.31 | 4.9 | 1.11 | 28.98 | 1.8 | 18.19 | 2.05 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.694 | 1.25 | 1.85478 / 24.8 | element 1 |
| 2 | 36.692 | 5.09 | 1.497 / 81.5 | element 2 |
| 3 | 351.098 | 0.15 | air |  |
| 4 | 37.818 | 3.63 | 1.59522 / 67.7 | element 3 |
| 5 | 144.011 | 0.1 | air |  |
| 6 | 32.749 | 2.61 | 1.59522 / 67.7 | element 4 |
| 7 | 70.333 | d7 | air |  |
| 8 | 113.068 | 0.45 | 2.001 / 29.1 | element 5 |
| 9 | 7.545 | 3.71 | air |  |
| 10 | -33.501 | 0.4 | 1.91082 / 35.3 | element 6 |
| 11 | 23.071 | 0.12 | air |  |
| 12 | 14.104 | 3.4 | 1.95906 / 17.5 | element 7 |
| 13 | -19.233 | 0.4 | 2.001 / 29.1 | element 8 |
| 14 | 59.892 | d14 | air |  |
| 15 | infinity | 0.34 | air | stop |
| 16 | 12.356 | 3.24 | 1.58313 / 59.4 | element 9, asphere |
| 17 | -43.588 | 6.06 | air | asphere |
| 18 | -33.488 | 0.45 | 2.001 / 29.1 | element 10 |
| 19 | 16.641 | 1.98 | air |  |
| 20 | 41.86 | 2.22 | 1.48749 / 70.2 | element 11 |
| 21 | -14.224 | d21 | air |  |
| 22 | 15.458 | 2.66 | 1.55332 / 71.7 | element 12, asphere |
| 23 | -20.46 | 0.5 | 1.85478 / 24.8 | element 13 |
| 24 | -28.023 | d24 | air |  |
| 25 | infinity | 1.44 | 1.51633 / 64.1 |  |
| 26 | infinity | 3.81 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | -0.267885 | -2.16198E-05 | -1.62899E-08 | -1.14778E-09 |
| 17 | -1.91247 | 4.91855E-05 | -2.11045E-07 | 0 |
| 22 | -1.52968 | 1.83889E-05 | -1.3795E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 13.51 | mm | 0.054 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.85 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 9.71 | mm | 0.0388 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 17.95 | mm | 0.0718 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.17 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 42.23 | mm | 0.169 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 22.62 | mm | 0.0905 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.06 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 155.31 | mm | 0.621 | printed | TABLE-US-00003 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 6.8 | mm | 0.0777 | printed | TABLE-US-00003 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 1.11 deg, position 4 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 2.75981): the printed height is that without distortion.
