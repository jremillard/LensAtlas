# Zoom lens, 13 elements, 16.09 to 75.78 mm, f/2.07 to 6

- lens: US10031323B2/example-1
- source: US10031323B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.09 to 75.78
- f_number: 2.07 to 6
- half_field_deg: 36.26 to 10.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 4 aspheric surfaces. The focal length is 16.09 to 75.78
mm at f/2.07 to 6, with a half field of 36.26 to 10.17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d20 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.09 | 2.07 | 36.26 | 0.58 | 24.56 | 2.63 | 7.27 | 15.19 |
| 2 | 41.83 | 5.15 | 18.01 | 12.48 | 7.3 | 7.73 | 4.13 | 27.94 |
| 3 | 75.78 | 6 | 10.17 | 22.7 | 1.39 | 17.32 | 2.17 | 26.84 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.63 | 2 | 1.94595 / 18 | element 1 |
| 2 | 56.329 | 4.84 | 1.6968 / 55.5 | element 2 |
| 3 | 118.394 | 0.15 | air |  |
| 4 | 37.508 | 5.23 | 1.6968 / 55.5 | element 3 |
| 5 | 135.72 | d5 | air |  |
| 6 | 111.098 | 1.2 | 1.883 / 40.8 | element 4 |
| 7 | 13.991 | 7.31 | air |  |
| 8 | -34.445 | 0.9 | 1.804 / 46.6 | element 5 |
| 9 | 29.297 | 0.12 | air |  |
| 10 | 25.901 | 3.36 | 2.00178 / 19.3 | element 6 |
| 11 | 924.715 | d11 | air | asphere |
| 12 | 13.866 | 6.19 | 1.76802 / 49.2 | element 7, asphere |
| 13 | 116.21 | 0.12 | air |  |
| 14 | 16.899 | 0.52 | 1.84666 / 23.8 | element 8, asphere |
| 15 | 10.637 | 5.09 | air |  |
| 16 | 20.341 | 3.92 | 1.59282 / 68.6 | element 9 |
| 17 | -32.483 | 0.15 | air |  |
| 18 | -30.949 | 0.7 | 1.92286 / 20.9 | element 10 |
| 19 | -86.436 | 1.34 | air |  |
| 20 | infinity | d20 | air | stop |
| 21 | 795.325 | 0.7 | 1.6968 / 55.5 | element 11 |
| 22 | 17.43 | 2.29 | 1.68893 / 31.1 | element 12 |
| 23 | 26.588 | d23 | air |  |
| 24 | 19.148 | 4.35 | 1.48749 / 70.2 | element 13, asphere |
| 25 | 187.841 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 5698.19 | 1.68666E-06 | -9.06463E-09 | 2.71886E-10 | -1.17899E-12 |
| 12 | -0.508067 | 1.27424E-05 | 5.68407E-09 | 3.97908E-10 | 0 |
| 14 | -0.512841 | -1.4583E-05 | -2.79382E-08 | -2.06681E-09 | 6.24676E-12 |
| 24 | 0 | -4.03606E-05 | 8.1432E-08 | -7.37539E-10 | 2.06121E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.09 | mm | 0.0644 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.19 | mm | 0.0608 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.26 deg, position 1 | 11.8 | mm | 0.236 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 41.83 | mm | 0.167 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.94 | mm | 0.112 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.01 deg, position 2 | 13.6 | mm | 0.272 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 75.78 | mm | 0.303 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 26.84 | mm | 0.107 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.17 deg, position 3 | 13.6 | mm | 0.272 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 10.4154), `ih_3` (calculated 13.9635): the printed height
  is that without distortion.
