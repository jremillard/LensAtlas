# Zoom lens, 8 elements, 18.1 to 51.8 mm, f/3.67 to 7

- lens: US10042144B2/embodiment-2
- source: US10042144B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.1 to 51.8
- f_number: 3.67 to 7
- half_field_deg: 36.92 to 14.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Image pickup apparatus". It has 8 elements
and 4 aspheric surfaces. The focal length is 18.1 to 51.8 mm at f/3.67 to 7, with a half field of
36.92 to 14.71 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 18.1 | 3.67 | 36.92 | 22.95 | 7.09 | 8.98 |
| 2 | 35.51 | 5.32 | 20.96 | 6.53 | 7 | 19.09 |
| 3 | 51.8 | 7 | 14.71 | 1.55 | 6.26 | 29.84 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 387.771 | 2 | 1.85135 / 40.1 | element 1 |
| 2 | 15.233 | 2.8 | air | asphere |
| 3 | 16.835 | 2.5 | 1.92286 / 20.9 | element 2 |
| 4 | 26.188 | d4 | air |  |
| 5 | infinity | 0.3 | air | stop |
| 6 | 9.622 | 3.3 | 1.58313 / 59.4 | element 3, asphere |
| 7 | 34.395 | 0.4 | air |  |
| 8 | 17.167 | 1.9 | 1.60311 / 60.6 | element 4 |
| 9 | 105.98 | 0.8 | air |  |
| 10 | -22.467 | 1.1 | 1.84666 / 23.8 | element 5 |
| 11 | 54.827 | 0.8 | air |  |
| 12 | 54.827 | 1.7 | 1.55332 / 71.7 | element 6 |
| 13 | -23.447 | d13 | air | asphere |
| 14 | -27.978 | 2 | 1.80518 / 25.4 | element 7 |
| 15 | -13.562 | 1.5 | air |  |
| 16 | -10.128 | 1.2 | 1.76802 / 49.2 | element 8 |
| 17 | -49.739 | d17 | air | asphere |
| 18 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 21 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.480469 | 2.12585E-05 | 1.51789E-07 | -7.73775E-10 | 5.14417E-12 |
| 6 | -0.658806 | 1.05105E-04 | 1.75844E-06 | -7.89799E-09 | 6.29525E-10 |
| 13 | 0 | 3.1514E-04 | 2.92427E-06 | 9.052E-08 | 0 |
| 17 | 0 | -2.37683E-05 | -1.56665E-07 | 2.65842E-09 | -3.47758E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.1 | mm | 0.0724 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 11.1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.92 deg, position 1 | 13.6 | mm | 0.272 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 35.51 | mm | 0.142 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 21.21 | mm | 0.0848 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.96 deg, position 2 | 13.6 | mm | 0.272 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 51.8 | mm | 0.207 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 31.96 | mm | 0.128 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.71 deg, position 3 | 13.6 | mm | 0.272 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 11.6312): the printed height is that without distortion.
