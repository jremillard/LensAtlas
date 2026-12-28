# Zoom lens, 14 elements, 9.09 to 38.79 mm, f/2.03 to 2.58

- lens: US10120170B2/example-2
- source: US10120170B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.09 to 38.79
- f_number: 2.03 to 2.58
- half_field_deg: 35.45 to 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 3 aspheric surfaces. The focal length is 9.09 to 38.79
mm at f/2.03 to 2.58, with a half field of 35.45 to 11.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.09 | 2.03 | 35.45 | 0.31 | 23.66 | 5.18 | 4.89 | 2.02 |
| 2 | 12.48 | 2.17 | 31.51 | 0.31 | 14.05 | 6.19 | 5.22 | 4.74 |
| 3 | 38.79 | 2.58 | 11.5 | 14.87 | 1.13 | 5.97 | 16.98 | 0.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.46 | 0.9 | 1.95906 / 17.5 | element 1 |
| 2 | 22.075 | 3.99 | 1.83481 / 42.7 | element 2 |
| 3 | 173.492 | d3 | air |  |
| 4 | 116.516 | 0.65 | 1.7725 / 49.6 | element 3 |
| 5 | 10.448 | 4.61 | air |  |
| 6 | -27.237 | 0.5 | 1.7725 / 49.5 | element 4, asphere |
| 7 | 37.051 | 0.1 | air |  |
| 8 | 26.969 | 1.39 | 1.95906 / 17.5 | element 5 |
| 9 | 179.793 | d9 | air |  |
| 10 | infinity | 0.5 | air | stop |
| 11 | 13.213 | 2.93 | 1.72916 / 54.7 | element 6 |
| 12 | 398.246 | 1.57 | air |  |
| 13 | 68.201 | 0.55 | 1.72047 / 34.7 | element 7 |
| 14 | 9.492 | 2.4 | 1.72903 / 54 | element 8 |
| 15 | 26.465 | d15 | air | asphere |
| 16 | 25.168 | 4.1 | 1.497 / 81.5 | element 9 |
| 17 | -9.923 | 0.65 | 1.834 / 37.2 | element 10 |
| 18 | -14.411 | d18 | air |  |
| 19 | -18.511 | 0.65 | 1.7495 / 35.3 | element 11 |
| 20 | 34.889 | 0.2 | air |  |
| 21 | 16.937 | 3.54 | 1.7725 / 49.5 | element 12, asphere |
| 22 | -33.704 | d22 | air |  |
| 23 | -27.553 | 2.46 | 1.84666 / 23.9 | element 13 |
| 24 | -13.171 | 0.75 | 1.762 / 40.1 | element 14 |
| 25 | 166.77 | 3.57 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -6.4114E-06 | 5.57684E-08 | -3.27125E-09 | 1.93183E-11 |
| 15 | 0 | 1.38941E-04 | 8.79835E-07 | -6.39494E-10 | 1.22023E-10 |
| 21 | 0 | -6.11525E-05 | 3.48246E-08 | 1.95888E-09 | -2.03717E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.09 | mm | 0.0364 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.57 | mm | 0.0143 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.45 deg, position 1 | 6.47 | mm | 0.129 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 12.48 | mm | 0.0499 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 3.57 | mm | 0.0143 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 31.51 deg, position 2 | 7.65 | mm | 0.153 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 38.79 | mm | 0.155 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 3.57 | mm | 0.0194 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.5 deg, position 3 | 7.89 | mm | 0.158 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 5.58881), `ih_2` (calculated 6.78129), `ih_3` (calculated
  8.06311): the printed height is that without distortion.
