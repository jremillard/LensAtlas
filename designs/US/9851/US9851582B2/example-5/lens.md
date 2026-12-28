# Zoom lens, 16 elements, 3.94 to 117.14 mm, f/1.85 to 3.3

- lens: US9851582B2/example-5
- source: US9851582B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.94 to 117.14
- f_number: 1.85 to 3.3
- half_field_deg: 36.9 to 1.34
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 16 elements and 2 aspheric surfaces. The focal length is 3.94 to 117.14
mm at f/1.85 to 3.3, with a half field of 36.9 to 1.34 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d27 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.94 | 1.85 | 36.9 | 0.71 | 39.18 | 8.86 | 4.33 | 9.03 |
| 2 | 25.79 | 2.67 | 6.09 | 28.85 | 11.04 | 5.15 | 1.82 | 15.26 |
| 3 | 117.14 | 3.3 | 1.34 | 38.22 | 1.66 | 3.09 | 12.23 | 6.91 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.38 | 1.76 | 1.8061 / 33.3 | element 1 |
| 2 | 48.911 | 6.68 | 1.437 / 95.1 | element 2 |
| 3 | -191.883 | 0.17 | air |  |
| 4 | 65.434 | 3.13 | 1.497 / 81.5 | element 3 |
| 5 | 393.082 | 0.17 | air |  |
| 6 | 35.355 | 4.36 | 1.59522 / 67.7 | element 4 |
| 7 | 136.223 | d7 | air |  |
| 8 | 118.188 | 0.79 | 1.883 / 40.8 | element 5 |
| 9 | 8.067 | 3.39 | air |  |
| 10 | 466.002 | 0.6 | 2.00069 / 25.5 | element 6 |
| 11 | 53.941 | 1.32 | air |  |
| 12 | -22.7 | 0.75 | 1.91082 / 35.3 | element 7 |
| 13 | 54.499 | 0.19 | air |  |
| 14 | 24.698 | 2.16 | 2.10205 / 16.8 | element 8 |
| 15 | -98.944 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 11.851 | 3.54 | 1.75501 / 51.2 | element 9, asphere |
| 18 | -75.163 | 1.61 | air | asphere |
| 19 | 408.966 | 0.75 | 1.7495 / 35.3 | element 10 |
| 20 | 10.31 | 0.39 | air |  |
| 21 | 13.233 | 3.63 | 1.43387 / 95.1 | element 11 |
| 22 | -13.688 | 0.17 | air |  |
| 23 | -19.138 | 0.6 | 1.61272 / 58.7 | element 12 |
| 24 | 16.034 | 2.06 | air |  |
| 25 | 33.988 | 2.5 | 1.497 / 81.5 | element 13 |
| 26 | -11.947 | 0.6 | 1.6968 / 55.5 | element 14 |
| 27 | -23.512 | d27 | air |  |
| 28 | 16.243 | 2.97 | 1.59522 / 67.7 | element 15 |
| 29 | -16.217 | 0.6 | 1.90366 / 31.3 | element 16 |
| 30 | -36.089 | d30 | air |  |
| 31 | infinity | 2.01 | 1.51633 / 64.1 |  |
| 32 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | -1.04299 | 4.53942E-05 | 1.60642E-07 | 2.20262E-11 |
| 18 | -61.9472 | 4.00026E-05 | -5.05699E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.94 | mm | 0.0158 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 11.36 | mm | 0.0454 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.9 deg, position 1 | 2.75 | mm | 0.055 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 25.79 | mm | 0.103 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 17.58 | mm | 0.0703 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.09 deg, position 2 | 2.75 | mm | 0.055 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 117.14 | mm | 0.469 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9.24 | mm | 0.0586 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.34 deg, position 3 | 2.75 | mm | 0.055 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
