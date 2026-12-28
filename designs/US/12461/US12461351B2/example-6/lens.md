# Zoom lens, 22 elements, 45.23 to 130.93 mm, f/2.28

- lens: US12461351B2/example-6
- source: US12461351B2
- example: Numerical Example 6, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 45.23 to 130.93
- f_number: 2.28
- half_field_deg: 27.16 to 10.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
22 elements and one aspheric surface. The focal length is 45.23 to 130.93 mm at f/2.28, with a half
field of 27.16 to 10.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d14 | d21 | d23 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 45.23 | 2.28 | 27.16 | 1.49 | 36.68 | 4.01 | 19.22 |
| 2 | 70.57 | 2.28 | 18.2 | 25.89 | 11.42 | 11.02 | 13.07 |
| 3 | 130.93 | 2.28 | 10.05 | 52.41 | 4.68 | 2.9 | 1.41 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7672.555 | 6.65 | 1.58913 / 61.1 | element 1 |
| 2 | -225.147 | 0.2 | air |  |
| 3 | -767.344 | 2.9 | 1.6968 / 55.5 | element 2 |
| 4 | 198.409 | 25.92 | air |  |
| 5 | -112.01 | 2.35 | 1.64 / 60.1 | element 3 |
| 6 | 123.22 | 4.6 | 1.84669 / 23.9 | element 4 |
| 7 | 353.607 | 4.38 | air |  |
| 8 | 5064.449 | 7.51 | 1.497 / 81.5 | element 5 |
| 9 | -109.123 | 0.3 | air |  |
| 10 | 217.899 | 2.3 | 1.84669 / 23.9 | element 6 |
| 11 | 84.173 | 12.63 | 1.497 / 81.5 | element 7 |
| 12 | -168.758 | 3.49 | air |  |
| 13 | 74.875 | 8.75 | 1.713 / 53.9 | element 8 |
| 14 | 392.574 | d14 | air |  |
| 15 | -7053.255 | 1.3 | 1.53775 / 74.7 | element 9 |
| 16 | 43.049 | 5.32 | air |  |
| 17 | -171.199 | 1.2 | 1.65412 / 39.7 | element 10 |
| 18 | 47.388 | 4.43 | 1.80808 / 22.7 | element 11 |
| 19 | 236.909 | 4.09 | air |  |
| 20 | -55.824 | 1.3 | 1.56883 / 56.4 | element 12 |
| 21 | -330.848 | d21 | air |  |
| 22 | -74.569 | 1.4 | 1.43875 / 94.7 | element 13 |
| 23 | 1960.366 | d23 | air |  |
| 24 | infinity | 1.42 | air | stop |
| 25 | 87.533 | 6 | 1.8919 / 37.1 | element 14 |
| 26 | -186.364 | d26 | air | asphere |
| 27 | 45.603 | 6.39 | 1.713 / 53.9 | element 15 |
| 28 | 278.988 | 1.88 | air |  |
| 29 | 104.458 | 2 | 1.85478 / 24.8 | element 16 |
| 30 | 28.971 | 11.39 | 1.43875 / 94.7 | element 17 |
| 31 | -113.841 | 3.61 | air |  |
| 32 | 381.703 | 7.57 | 1.62041 / 60.3 | element 18 |
| 33 | -33.958 | 1.3 | 1.8 / 29.8 | element 19 |
| 34 | -178.262 | 0.49 | air |  |
| 35 | 114.848 | 7.94 | 1.89286 / 20.4 | element 20 |
| 36 | -30.923 | 1.2 | 1.85025 / 30.1 | element 21 |
| 37 | 38.569 | 10.34 | air |  |
| 38 | 76.23 | 3.33 | 1.83481 / 42.7 | element 22 |
| 39 | 848.576 | 52.91 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 26 | 0 | 1.17356E-06 | -2.93279E-11 | -7.86095E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45.23 | mm | 0.181 | printed | TABLE-US-00016 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 52.91 | mm | 0.212 | printed | TABLE-US-00016 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 27.16 deg, position 1 | 23.2 | mm | 0.464 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 70.57 | mm | 0.282 | printed | TABLE-US-00016 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.91 | mm | 0.212 | printed | TABLE-US-00016 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.2 deg, position 2 | 23.2 | mm | 0.464 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 130.93 | mm | 0.524 | printed | TABLE-US-00016 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 52.91 | mm | 0.212 | printed | TABLE-US-00016 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.05 deg, position 3 | 23.2 | mm | 0.464 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 22.018), `ih_2` (calculated 23.8453), `ih_3` (calculated
  24.4953): the printed height is that without distortion.
