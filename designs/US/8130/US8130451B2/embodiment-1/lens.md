# Zoom lens, 14 elements, 1.96 to 114.22 mm, f/1.86 to 5.04

- lens: US8130451B2/embodiment-1
- source: US8130451B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 1.96 to 114.22
- f_number: 1.86 to 5.04
- half_field_deg: 30.44 to 0.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera including the
same". It has 14 elements and one aspheric surface. The focal length is 1.96 to 114.22 mm at f/1.86
to 5.04, with a half field of 30.44 to 0.58 degrees. The table gives 6 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d14 | d17 | d20 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.96 | 1.86 | 30.44 | 0.8 | 22.51 | 0.7 | 6.2 | 7.61 |
| 2 | 8.89 | 3.48 | 7.37 | 13.82 | 9.49 | 0.7 | 3.63 | 10.18 |
| 3 | 22.96 | 4.02 | 2.87 | 18.16 | 5.15 | 0.7 | 2.23 | 11.58 |
| 4 | 70.48 | 4.5 | 0.93 | 21.97 | 1.34 | 0.7 | 8.1 | 5.71 |
| 5 | 87.89 | 4.7 | 0.75 | 21.97 | 1.34 | 3.7 | 6.69 | 4.07 |
| 6 | 114.22 | 5.04 | 0.58 | 21.97 | 1.34 | 6.7 | 6.3 | 1.46 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.115 | 1.6 | 1.80518 / 25.4 | element 1 |
| 2 | 28.183 | 5.51 | 1.48749 / 70.2 | element 2 |
| 3 | -319.832 | 0.15 | air |  |
| 4 | 28.377 | 3.59 | 1.618 / 63.3 | element 3 |
| 5 | 235.037 | 0.15 | air |  |
| 6 | 25.819 | 1.94 | 1.6516 / 58.5 | element 4 |
| 7 | 42.915 | d7 | air |  |
| 8 | 33.928 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 6.347 | 2.3 | air |  |
| 10 | -10.901 | 0.5 | 1.816 / 46.6 | element 6 |
| 11 | 7.451 | 0.55 | air |  |
| 12 | 8.613 | 2.1 | 1.84666 / 23.9 | element 7 |
| 13 | -20.048 | 0.5 | 1.7725 / 49.6 | element 8 |
| 14 | 25.633 | d14 | air |  |
| 15 | infinity | 0.8 | air | stop |
| 16 | 14.709 | 1.76 | 1.48749 / 70.2 | element 9 |
| 17 | -10.65 | d17 | air |  |
| 18 | -8.077 | 0.5 | 1.883 / 40.8 | element 10 |
| 19 | 21.609 | 1.42 | 1.84666 / 23.9 | element 11 |
| 20 | -22.197 | d20 | air |  |
| 21 | 14.876 | 1.7 | 1.58313 / 59.4 | element 12, asphere |
| 22 | -17.012 | 0.15 | air |  |
| 23 | -45.154 | 0.5 | 1.92286 / 18.9 | element 13 |
| 24 | 17.344 | 1.86 | 1.804 / 46.6 | element 14 |
| 25 | -13.466 | d25 | air |  |
| 26 | infinity | 1 | 1.51633 / 64.1 |  |
| 27 | infinity | 2.86 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 21 | -4.64973 | -2.06221E-04 | -3.08941E-06 | 1.06856E-07 | 4.86653E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.96 | mm | 0.00784 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 11.14 | mm | 0.0446 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 30.44 deg, position 1 | 1.15 | mm | 0.023 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 8.89 | mm | 0.0356 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 13.7 | mm | 0.0548 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.37 deg, position 2 | 1.15 | mm | 0.023 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 22.96 | mm | 0.0918 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 15.1 | mm | 0.0604 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.87 deg, position 3 | 1.15 | mm | 0.023 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 70.48 | mm | 0.282 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 9.23 | mm | 0.0369 | printed | TABLE-US-00001 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 0.93 deg, position 4 | 1.15 | mm | 0.023 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 87.89 | mm | 0.352 | printed | TABLE-US-00001 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 7.6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 0.75 deg, position 5 | 1.15 | mm | 0.023 | printed | TABLE-US-00001 or the text next to it |
| f_6 | focal length | position 6 | 114.22 | mm | 0.457 | printed | TABLE-US-00001 or the text next to it |
| bf_6 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 6 | 4.99 | mm | 0.0571 | printed | TABLE-US-00001 or the text next to it |
| ih_6 | image height of the chief ray, magnitude | 0.58 deg, position 6 | 1.15 | mm | 0.023 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 1.09398): the printed height is that without distortion.
