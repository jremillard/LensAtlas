# Zoom lens, 16 elements, 16.48 to 27.08 mm, f/2.9

- lens: US12800892B2/example-2
- source: US12800892B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 27.08
- f_number: 2.9
- half_field_deg: 47.52 to 37.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
16 elements and 3 aspheric surfaces. The focal length is 16.48 to 27.08 mm at f/2.9, with a half
field of 47.52 to 37.53 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d11 | d27 |
|---|---|---|---|---|---|---|
| 1 | 16.48 | 2.9 | 47.52 | 25.15 | 3.9 | 2.49 |
| 2 | 23.24 | 2.9 | 39.27 | 13.5 | 2.69 | 10.26 |
| 3 | 27.08 | 2.9 | 37.53 | 8.5 | 2.66 | 14.44 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.904 | 1.4 | 1.95375 / 32.3 | element 1 |
| 2 | 20.247 | 0.05 | 1.5164 / 52.2 | element 2 |
| 3 | 18.373 | 5.67 | air | asphere |
| 4 | 44.033 | 1.2 | 1.71828 / 55.3 | element 3 |
| 5 | 25.653 | 6.21 | air |  |
| 6 | -106.598 | 1 | 1.497 / 81.7 | element 4 |
| 7 | 32.583 | 0.15 | air |  |
| 8 | 29.498 | 5.11 | 2.02677 / 28.4 | element 5 |
| 9 | 288.201 | d9 | air |  |
| 10 | -18.019 | 1.2 | 1.51588 / 64.6 | element 6 |
| 11 | -30.092 | d11 | air |  |
| 12 | infinity | 1.8 | air | stop |
| 13 | 117.663 | 5.12 | 1.497 / 81.7 | element 7 |
| 14 | -23.189 | 0.15 | air |  |
| 15 | 36.389 | 7.48 | 1.53775 / 74.7 | element 8 |
| 16 | -18.38 | 1.3 | 1.91082 / 35.2 | element 9 |
| 17 | -66.282 | 4.31 | air |  |
| 18 | -61.062 | 2.4 | 1.84666 / 23.9 | element 10 |
| 19 | -25.843 | 1 | 1.6134 / 44.3 | element 11 |
| 20 | 110.697 | 4.38 | air |  |
| 21 | 42.465 | 6.11 | 1.497 / 81.7 | element 12 |
| 22 | -27.481 | 0.15 | air |  |
| 23 | 23.479 | 7.82 | 1.53775 / 74.7 | element 13 |
| 24 | -24.794 | 1 | 1.83481 / 42.7 | element 14 |
| 25 | 21.148 | 4.28 | air |  |
| 26 | -55.112 | 1.7 | 1.58313 / 59.4 | element 15, asphere |
| 27 | -378.334 | d27 | air | asphere |
| 28 | -762.923 | 8.13 | 1.48749 / 70.2 | element 16 |
| 29 | -30.263 | 10.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -9.89514E-06 | 5.32321E-08 | -1.00711E-09 | 7.77335E-12 | -3.77833E-14 | 9.76335E-17 | -1.12886E-19 |
| 26 | 0 | -3.77487E-05 | 4.15778E-08 | -2.33823E-09 | 4.73379E-12 | 3.1676E-14 | 0 | 0 |
| 27 | 0 | 5.5154E-06 | 9.32432E-09 | -6.53949E-10 | 1.29016E-12 | 1.57567E-14 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.79 | mm | 0.0432 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 47.52 deg, position 1 | 18 | mm | 0.36 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 23.24 | mm | 0.093 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 10.79 | mm | 0.0432 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 39.27 deg, position 2 | 19 | mm | 0.38 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 27.08 | mm | 0.108 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 10.79 | mm | 0.0432 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 37.53 deg, position 3 | 20.8 | mm | 0.416 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 15.5559), `ih_2` (calculated 17.8512), `ih_3` (calculated
  19.7636): the printed height is that without distortion.
