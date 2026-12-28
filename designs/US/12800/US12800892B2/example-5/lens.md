# Zoom lens, 16 elements, 16.48 to 27.17 mm, f/2.88

- lens: US12800892B2/example-5
- source: US12800892B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 27.17
- f_number: 2.88
- half_field_deg: 47.52 to 37.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
16 elements and 3 aspheric surfaces. The focal length is 16.48 to 27.17 mm at f/2.88, with a half
field of 47.52 to 37.44 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d11 | d13 | d19 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 2.88 | 47.52 | 24.37 | 4.89 | 4.91 | 7.96 | 16.21 |
| 2 | 20 | 2.88 | 43.53 | 13.82 | 5.8 | 4 | 7.6 | 19.66 |
| 3 | 27.17 | 2.88 | 37.44 | 1.32 | 7.29 | 2.51 | 6.03 | 27.57 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.64 | 1.4 | 1.95375 / 32.3 | element 1 |
| 2 | 23.024 | 0.05 | 1.53344 / 52.7 | element 2 |
| 3 | 20.291 | 7.18 | air | asphere |
| 4 | 78.77 | 1.2 | 1.48749 / 70.2 | element 3 |
| 5 | 22.698 | 8.88 | air |  |
| 6 | -42.275 | 1.1 | 1.497 / 81.7 | element 4 |
| 7 | 65.581 | 0.28 | air |  |
| 8 | 44.155 | 5.88 | 1.90043 / 37.4 | element 5 |
| 9 | -77.8 | d9 | air |  |
| 10 | 59.947 | 2.04 | 1.7725 / 49.6 | element 6 |
| 11 | -497.873 | d11 | air |  |
| 12 | -27.717 | 0.85 | 1.804 / 46.5 | element 7 |
| 13 | -816.567 | d13 | air |  |
| 14 | infinity | 0.61 | air | stop |
| 15 | 54.261 | 5.36 | 1.497 / 81.7 | element 8 |
| 16 | -26.826 | 0.15 | air |  |
| 17 | 35.997 | 7.28 | 1.497 / 81.7 | element 9 |
| 18 | -20.476 | 0.95 | 1.83481 / 42.7 | element 10 |
| 19 | -62.913 | d19 | air |  |
| 20 | -81.113 | 1.9 | 1.90366 / 31.3 | element 11 |
| 21 | -34.112 | 0.9 | 1.6134 / 44.3 | element 12 |
| 22 | 151.041 | 2.98 | air |  |
| 23 | 27.944 | 7.98 | 1.497 / 81.7 | element 13 |
| 24 | -27.944 | 0.25 | air |  |
| 25 | -74.984 | 6.77 | 1.53775 / 74.7 | element 14 |
| 26 | -15.36 | 1 | 1.8707 / 40.7 | element 15 |
| 27 | 729.466 | 1.42 | air |  |
| 28 | -161.561 | 1.7 | 1.58283 / 59.5 | element 16, asphere |
| 29 | 769.541 | d29 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -1.18963E-05 | 1.98677E-08 | -2.70116E-10 | 8.62807E-13 | -1.49474E-15 |
| 28 | 0 | -1.07322E-04 | 5.6409E-07 | -5.66215E-09 | 4.0503E-11 | -9.87271E-14 |
| 29 | 0 | -6.27071E-05 | 4.21985E-07 | -2.67643E-09 | 1.64691E-11 | -3.83373E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.21 | mm | 0.0648 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 47.52 deg, position 1 | 18 | mm | 0.36 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.66 | mm | 0.0786 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 43.53 deg, position 2 | 19 | mm | 0.38 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 27.17 | mm | 0.109 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 27.57 | mm | 0.11 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 37.44 deg, position 3 | 20.8 | mm | 0.416 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 15.8738), `ih_2` (calculated 17.48), `ih_3` (calculated
  20.0218): the printed height is that without distortion.
