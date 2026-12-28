# Zoom lens, 14 elements, 4.07 to 159.31 mm, f/1.65 to 4.9

- lens: US10338359B2/data-3
- source: US10338359B2
- example: Numerical Data 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.07 to 159.31
- f_number: 1.65 to 4.9
- half_field_deg: 38.5 to 1.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus using
the same". It has 14 elements and 4 aspheric surfaces. The focal length is 4.07 to 159.31 mm at
f/1.65 to 4.9, with a half field of 38.5 to 1.15 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d14 | d15 | d17 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.07 | 1.65 | 38.5 | 0.52 | 30.3 | 5.39 | 2.86 | 4.36 | 1.97 |
| 2 | 39.62 | 3 | 4.55 | 24.77 | 6.06 | 2.84 | 0.89 | 7.67 | 3.18 |
| 3 | 159.31 | 4.9 | 1.15 | 30.09 | 0.73 | 0.49 | 0.81 | 1.89 | 11.38 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.639 | 1.4 | 2.00069 / 25.5 | element 1 |
| 2 | 35.816 | 5.41 | 1.497 / 81.5 | element 2 |
| 3 | 201.153 | 0.15 | air |  |
| 4 | 41.082 | 2.91 | 1.59522 / 67.7 | element 3 |
| 5 | 123.708 | 0.1 | air |  |
| 6 | 30.7 | 3.09 | 1.59522 / 67.7 | element 4 |
| 7 | 71.843 | d7 | air |  |
| 8 | 41.302 | 0.65 | 2.001 / 29.1 | element 5 |
| 9 | 6.713 | 4.82 | air |  |
| 10 | -30.942 | 2.01 | 1.95906 / 17.5 | element 6 |
| 11 | -11.476 | 0.45 | 1.91082 / 35.3 | element 7 |
| 12 | 25.266 | 0.16 | air |  |
| 13 | 15.297 | 1.52 | 1.95906 / 17.5 | element 8 |
| 14 | 61.954 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 12.972 | 3.46 | 1.6935 / 53.2 | element 9, asphere |
| 17 | -29.43 | d17 | air | asphere |
| 18 | 1359.11 | 0.5 | 2.00069 / 25.5 | element 10 |
| 19 | 12.092 | 0.1 | air |  |
| 20 | 8.803 | 1.46 | 1.497 / 81.5 | element 11 |
| 21 | 12.758 | 2.05 | air |  |
| 22 | 10.101 | 2.71 | 1.55332 / 71.7 | element 12, asphere |
| 23 | -14.182 | d23 | air | asphere |
| 24 | -108.793 | 0.4 | 1.95375 / 32.3 | element 13 |
| 25 | 7.392 | d25 | air |  |
| 26 | 20.768 | 1.99 | 1.80518 / 25.4 | element 14 |
| 27 | -16.752 | 2.28 | air |  |
| 28 | infinity | 2 | 1.51633 / 64.1 |  |
| 29 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | -0.831665 | 2.3125E-05 | 4.40949E-07 | 4.80355E-09 |
| 17 | 0 | 1.20953E-04 | 1.80874E-07 | 0 |
| 22 | -0.37381 | -1.01992E-04 | -4.01433E-07 | -4.16124E-08 |
| 23 | 0 | 2.29459E-04 | -8.56894E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.07 | mm | 0.0163 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.09 | mm | 0.0164 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.5 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 39.62 | mm | 0.158 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.09 | mm | 0.0198 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.55 deg, position 2 | 3.2 | mm | 0.064 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 159.31 | mm | 0.637 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.09 | mm | 0.0797 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.15 deg, position 3 | 3.2 | mm | 0.064 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
