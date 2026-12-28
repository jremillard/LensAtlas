# Zoom lens, 18 elements, 8.3 to 166 mm, f/2.7 to 5.6

- lens: US10095010B2/embodiment-5
- source: US10095010B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.3 to 166
- f_number: 2.7 to 5.6
- half_field_deg: 37.84 to 2.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 18 elements and 4 aspheric surfaces. The focal length is 8.3 to 166 mm
at f/2.7 to 5.6, with a half field of 37.84 to 2.56 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d13 | d15 | d16 | d22 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 8.3 | 2.7 | 37.84 | 0.9 | 0.72 | 40.43 | 20.51 | 3.18 | 2.08 | 12.6 |
| 2 | 55 | 4.8 | 7.67 | 28.55 | 0.39 | 13.11 | 2.62 | 6.32 | 15.14 | 14.28 |
| 3 | 166 | 5.6 | 2.56 | 40.4 | 0.75 | 0.9 | 0.5 | 0.19 | 18.63 | 19.06 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.294 | 1.62 | 1.90366 / 31.3 | element 1 |
| 2 | 47.534 | 6.94 | 1.43875 / 94.9 | element 2 |
| 3 | -379.596 | 0.17 | air |  |
| 4 | 47.353 | 3.47 | 1.497 / 81.5 | element 3 |
| 5 | 147.758 | 0.17 | air |  |
| 6 | 64.779 | 2.5 | 1.816 / 46.6 | element 4 |
| 7 | 239.7 | d7 | air |  |
| 8 | -679.065 | 0.9 | 1.883 / 40.8 | element 5 |
| 9 | 13.196 | 4.44 | air |  |
| 10 | 1398.192 | 1 | 1.58313 / 59.4 | element 6, asphere |
| 11 | 45.625 | 3.21 | air | asphere |
| 12 | -16.786 | 0.6 | 1.43875 / 94.9 | element 7 |
| 13 | 171.843 | d13 | air |  |
| 14 | 91.324 | 2.42 | 1.92286 / 18.9 | element 8 |
| 15 | -68.622 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 16.709 | 4.5 | 1.618 / 63.3 | element 9, asphere |
| 18 | -117.345 | 4.54 | air | asphere |
| 19 | 218.578 | 0.63 | 1.883 / 40.8 | element 10 |
| 20 | 16.108 | 0.67 | air |  |
| 21 | 20.453 | 3.8 | 1.43875 / 94.9 | element 11 |
| 22 | -25.105 | d22 | air |  |
| 23 | 16.7 | 0.6 | 1.95375 / 32.3 | element 12 |
| 24 | 13.042 | 2.34 | 1.48749 / 70.2 | element 13 |
| 25 | 101.262 | d25 | air |  |
| 26 | 412.526 | 1.69 | 1.80809 / 22.8 | element 14 |
| 27 | -25.07 | 0.82 | 1.8044 / 39.6 | element 15 |
| 28 | 16.975 | d28 | air |  |
| 29 | 75.103 | 3.57 | 1.48749 / 70.2 | element 16 |
| 30 | -25.288 | 0.73 | 2.00069 / 25.5 | element 17 |
| 31 | -50.092 | 0.17 | air |  |
| 32 | 33.179 | 4.03 | 1.48749 / 70.2 | element 18 |
| 33 | -37.573 | 4.97 | air |  |
| 34 | infinity | 1.8 | 1.51633 / 64.1 |  |
| 35 | infinity | 7.27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | -12980.2 | -1.94184E-05 | -4.52184E-07 | 2.68202E-09 |
| 11 | 3.92504 | -5.17436E-05 | -4.94444E-07 | 2.85052E-09 |
| 17 | -1.29155 | 2.4598E-05 | 1.39905E-08 | 2.36716E-10 |
| 18 | -157.864 | 9.94581E-06 | 2.50437E-08 | -2.04376E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 13.43 | mm | 0.0537 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.84 deg, position 1 | 6.45 | mm | 0.129 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 13.43 | mm | 0.0537 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.67 deg, position 2 | 7.41 | mm | 0.148 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 166 | mm | 0.664 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 13.43 | mm | 0.083 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.56 deg, position 3 | 7.41 | mm | 0.148 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 5.66438), `ih_2` (calculated 7.60918), `ih_3` (calculated
  7.56148): the printed height is that without distortion.
