# Zoom lens, 14 elements, 1.8 to 103.61 mm, f/1.85 to 5

- lens: US8130451B2/embodiment-4
- source: US8130451B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 1.8 to 103.61
- f_number: 1.85 to 5
- half_field_deg: 33.69 to 0.66
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera including the
same". It has 14 elements and 2 aspheric surfaces. The focal length is 1.8 to 103.61 mm at f/1.85 to
5, with a half field of 33.69 to 0.66 degrees. The table gives 5 positions.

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
| 1 | 1.8 | 1.85 | 33.69 | 1.2 | 20.95 | 0.8 | 6.65 | 7.06 |
| 2 | 5.24 | 2.15 | 12.89 | 10.3 | 8.7 | 2.24 | 5.59 | 9.05 |
| 3 | 18.92 | 2.63 | 3.63 | 17.88 | 3.05 | 2.35 | 2.01 | 11.84 |
| 4 | 40.79 | 2.19 | 1.68 | 21.81 | 1.6 | 1.61 | 4.53 | 8.95 |
| 5 | 103.61 | 5 | 0.66 | 23.51 | 1.19 | 1.16 | 10.95 | 2.39 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.285 | 1.6 | 1.8061 / 33.3 | element 1 |
| 2 | 25.643 | 6.16 | 1.497 / 81.5 | element 2 |
| 3 | -153.236 | 0.15 | air |  |
| 4 | 27.371 | 2.86 | 1.618 / 63.3 | element 3 |
| 5 | 82.833 | 0.15 | air |  |
| 6 | 23.411 | 2.51 | 1.618 / 63.3 | element 4 |
| 7 | 67.351 | d7 | air |  |
| 8 | 34.412 | 0.5 | 1.883 / 40.8 | element 5 |
| 9 | 3.914 | 3.2 | air |  |
| 10 | -17.522 | 0.5 | 1.87273 / 25.5 | element 6 |
| 11 | 14.013 | 0.2 | air |  |
| 12 | 8.147 | 3.52 | 1.84666 / 23.9 | element 7 |
| 13 | -7.773 | 0.5 | 1.7725 / 49.6 | element 8 |
| 14 | 22.15 | d14 | air |  |
| 15 | infinity | 0.84 | air | stop |
| 16 | 17.984 | 1.8 | 1.48749 / 70.2 | element 9, asphere |
| 17 | -8.568 | d17 | air |  |
| 18 | -8.138 | 0.5 | 1.883 / 40.8 | element 10 |
| 19 | 24.75 | 1.42 | 1.68553 / 29.7 | element 11 |
| 20 | -15.648 | d20 | air |  |
| 21 | 14.366 | 1.58 | 1.58313 / 59.4 | element 12, asphere |
| 22 | -22.475 | 0.15 | air |  |
| 23 | -556.537 | 0.55 | 1.92286 / 18.9 | element 13 |
| 24 | 15.256 | 1.6 | 1.80295 / 47.2 | element 14 |
| 25 | -17.136 | d25 | air |  |
| 26 | infinity | 1 | 1.51633 / 64.1 |  |
| 27 | infinity | 2.88 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | -0.476082 | -1.56211E-04 | -4.12033E-06 | 0 | 0 |
| 21 | -2.02715 | -1.74932E-04 | 5.66784E-06 | -7.5432E-07 | 3.31401E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.8 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.6 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.69 deg, position 1 | 1.2 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 5.24 | mm | 0.021 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.59 | mm | 0.0504 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.89 deg, position 2 | 1.2 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 18.92 | mm | 0.0757 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 15.38 | mm | 0.0615 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.63 deg, position 3 | 1.2 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_4 | focal length | position 4 | 40.79 | mm | 0.163 | printed | TABLE-US-00004 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 12.49 | mm | 0.05 | printed | TABLE-US-00004 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 1.68 deg, position 4 | 1.2 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_5 | focal length | position 5 | 103.61 | mm | 0.414 | printed | TABLE-US-00004 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 5.93 | mm | 0.0518 | printed | TABLE-US-00004 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 0.66 deg, position 5 | 1.2 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 1.13853): the printed height is that without distortion.
