# Zoom lens, 14 elements, 4.4 to 150 mm, f/1.8 to 4.8

- lens: US9146388B2/example-2
- source: US9146388B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 150
- f_number: 1.8 to 4.8
- half_field_deg: 34.26 to 1.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup device including
the same". It has 14 elements and 3 aspheric surfaces. The focal length is 4.4 to 150 mm at f/1.8 to
4.8, with a half field of 34.26 to 1.15 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d13 | d20 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 1.8 | 34.26 | 0.6 | 46.98 | 2.16 | 2.01 |
| 2 | 31.61 | 2.8 | 5.42 | 28.53 | 14.43 | 5.93 | 2.86 |
| 3 | 150 | 4.8 | 1.15 | 40.49 | 1.6 | 0.99 | 8.66 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.367 | 1.2 | 1.86451 / 24.3 | element 1 |
| 2 | 35.923 | 3.85 | 1.497 / 81.5 | element 2 |
| 3 | 249.645 | 0.15 | air |  |
| 4 | 53.7 | 2.23 | 1.497 / 81.5 | element 3 |
| 5 | 238.303 | 0.15 | air |  |
| 6 | 41.982 | 1.63 | 1.59522 / 67.7 | element 4 |
| 7 | 71.311 | d7 | air |  |
| 8 | 38.714 | 0.3 | 2.06342 / 26.7 | element 5 |
| 9 | 7.842 | 4.62 | air |  |
| 10 | -21.532 | 0.3 | 1.60311 / 60.6 | element 6 |
| 11 | 20.107 | 0.2 | air |  |
| 12 | 15.259 | 1.46 | 2.15132 / 14.3 | element 7 |
| 13 | 43.292 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 8.898 | 4.52 | 1.7725 / 49.5 | element 8, asphere |
| 16 | 65.952 | 0.15 | air | asphere |
| 17 | 19.398 | 0.6 | 1.84666 / 23.9 | element 9 |
| 18 | 6.614 | 1.1 | air |  |
| 19 | 8.328 | 3.39 | 1.55332 / 71.7 | element 10 |
| 20 | -23.244 | d20 | air | asphere |
| 21 | -57.962 | 1.1 | 1.95906 / 17.5 | element 11 |
| 22 | -11.827 | 0.4 | 1.83481 / 42.7 | element 12 |
| 23 | 10.177 | d23 | air |  |
| 24 | infinity | 8.5 | 1.90366 / 31.3 |  |
| 25 | infinity | 1.5 | air |  |
| 26 | 17.17 | 2.79 | 1.59522 / 67.7 | element 13 |
| 27 | -7.707 | 0.4 | 1.92286 / 18.9 | element 14 |
| 28 | -12.647 | 4.97 | air |  |
| 29 | infinity | 1.44 | 1.51633 / 64.1 |  |
| 30 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -0.234771 | 4.48906E-06 | 8.67393E-08 | 3.21744E-09 |
| 16 | 0 | 1.16343E-04 | -5.93189E-07 | 0 |
| 20 | -8.36369 | 4.90643E-05 | 1.58999E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.42 | mm | 0.0257 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.26 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 31.61 | mm | 0.126 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.42 | mm | 0.0257 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.42 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 150 | mm | 0.6 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.42 | mm | 0.075 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.15 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 2.85164): the printed height is that without distortion.
