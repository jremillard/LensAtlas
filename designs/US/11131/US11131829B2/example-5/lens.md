# Zoom lens, 18 elements, 18.51 to 193.98 mm, f/3.73 to 6.5

- lens: US11131829B2/example-5
- source: US11131829B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.51 to 193.98
- f_number: 3.73 to 6.5
- half_field_deg: 36.43 to 4.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
18 elements and 4 aspheric surfaces. The focal length is 18.51 to 193.98 mm at f/3.73 to 6.5, with a
half field of 36.43 to 4.03 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d24 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.51 | 3.73 | 36.43 | 0.9 | 22.74 | 3.02 | 3.9 | 2.86 | 13.43 |
| 2 | 59.64 | 5.46 | 12.9 | 24.06 | 7.67 | 1.56 | 3.56 | 4.66 | 31.04 |
| 3 | 193.98 | 6.5 | 4.03 | 47.27 | 2.04 | 1.12 | 7.39 | 1.26 | 44.18 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.949 | 1.5 | 1.95375 / 32.3 | element 1 |
| 2 | 50.903 | 7.17 | 1.497 / 81.5 | element 2 |
| 3 | -620.866 | 0.15 | air |  |
| 4 | 46.738 | 5.7 | 1.497 / 81.5 | element 3 |
| 5 | 236.016 | d5 | air |  |
| 6 | 105.709 | 1.4 | 1.8322 / 40.1 | element 4, asphere |
| 7 | 12.251 | 4.69 | air |  |
| 8 | -29.774 | 0.9 | 1.91082 / 35.3 | element 5 |
| 9 | 37.94 | 0.15 | air |  |
| 10 | 26.634 | 4.79 | 1.89286 / 20.4 | element 6 |
| 11 | -36.784 | 1.13 | air |  |
| 12 | -17.526 | 0.9 | 1.8322 / 40.1 | element 7, asphere |
| 13 | -30.108 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 32.905 | 2.27 | 1.84666 / 23.9 | element 8 |
| 16 | 777.503 | 3.11 | air |  |
| 17 | 28.334 | 5.63 | 1.48749 / 70.2 | element 9 |
| 18 | -28.058 | 3.42 | 2.00069 / 25.5 | element 10 |
| 19 | 73.118 | d19 | air |  |
| 20 | 19.291 | 0.8 | 1.762 / 40.1 | element 11 |
| 21 | 10.857 | 4.3 | 1.58313 / 59.4 | element 12 |
| 22 | -37.578 | d22 | air | asphere |
| 23 | 25.814 | 2.86 | 1.4971 / 81.6 | element 13, asphere |
| 24 | -90.644 | d24 | air |  |
| 25 | 36.367 | 0.8 | 1.90366 / 31.3 | element 14 |
| 26 | 13.288 | 2.67 | air |  |
| 27 | -43.322 | 5.31 | 1.75211 / 25.1 | element 15 |
| 28 | -9.967 | 0.8 | 1.85135 / 40.1 | element 16 |
| 29 | -109.873 | 3.67 | air |  |
| 30 | 28.509 | 6.97 | 1.5927 / 35.3 | element 17 |
| 31 | -36.033 | 1 | 1.8061 / 33.3 | element 18 |
| 32 | 1368.702 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 9.14513E-06 | -7.38095E-09 | -3.14416E-11 | 7.39203E-13 |
| 12 | 0 | -2.35381E-06 | -9.69249E-09 | -4.92156E-10 | 3.3404E-12 |
| 22 | 0 | 2.25602E-05 | -3.52908E-09 | -2.79217E-09 | 2.25558E-11 |
| 23 | 0 | -2.10517E-05 | 1.04625E-07 | -6.00169E-09 | 6.71029E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.51 | mm | 0.074 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.43 | mm | 0.0537 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.43 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 59.64 | mm | 0.239 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.04 | mm | 0.124 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.9 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 193.98 | mm | 0.776 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 44.18 | mm | 0.177 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.03 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 12.9653), `ih_2` (calculated 14.0117), `ih_3` (calculated
  13.9725): the printed height is that without distortion.
