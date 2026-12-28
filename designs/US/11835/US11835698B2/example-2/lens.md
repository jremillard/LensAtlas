# Zoom lens, 12 elements, 28.84 to 67.9 mm, f/2.91

- lens: US11835698B2/example-2
- source: US11835698B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 67.9
- f_number: 2.91
- half_field_deg: 32.68 to 17.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 28.84 to 67.9 mm at
f/2.91, with a half field of 32.68 to 17.67 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d6 | d8 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 2.91 | 32.68 | 57.92 | 8.29 | 3.9 | 2.47 | 14.87 | 13.5 |
| 2 | 39.96 | 2.91 | 27.27 | 33.76 | 6.33 | 5.86 | 1.63 | 17.32 | 19.41 |
| 3 | 67.9 | 2.91 | 17.67 | 0.9 | 1.87 | 10.33 | 6.57 | 17.42 | 26.94 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -531.035 | 1.75 | 1.7725 / 49.6 | element 1 |
| 2 | 37.215 | 8.97 | air |  |
| 3 | 55.848 | 2.67 | 1.92286 / 18.9 | element 2 |
| 4 | 75.855 | d4 | air |  |
| 5 | 48.808 | 3.2 | 1.91082 / 35.3 | element 3 |
| 6 | 215.861 | d6 | air |  |
| 7 | 834.033 | 2.75 | 1.59349 / 67 | element 4 |
| 8 | -76.184 | d8 | air |  |
| 9 | 42.644 | 6.59 | 1.497 / 81.5 | element 5 |
| 10 | -32.646 | 1.15 | 1.85478 / 24.8 | element 6 |
| 11 | 9510.014 | 4.24 | air |  |
| 12 | infinity | 3.41 | air | stop |
| 13 | -30.593 | 1.15 | 1.59551 / 39.2 | element 7 |
| 14 | 26.646 | 7.19 | 1.497 / 81.5 | element 8 |
| 15 | -42.944 | 0.15 | air |  |
| 16 | 173.357 | 3.42 | 2.001 / 29.1 | element 9 |
| 17 | -48.634 | d17 | air |  |
| 18 | 9944.835 | 0.75 | 1.8061 / 33.3 | element 10 |
| 19 | 57.905 | d19 | air |  |
| 20 | -32.063 | 2 | 1.5311 / 55.9 | element 11, asphere |
| 21 | -348.66 | 0.15 | air | asphere |
| 22 | 161.07 | 2.41 | 1.92286 / 20.9 | element 12 |
| 23 | -200 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 20 | 0 | -1.19984E-04 | 9.66918E-07 | -6.32003E-09 | 2.49515E-11 | -3.98821E-14 |
| 21 | 0 | -9.93325E-05 | 8.27469E-07 | -4.58548E-09 | 1.54002E-11 | -2.18663E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.5 | mm | 0.054 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.68 deg, position 1 | 18.5 | mm | 0.37 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 39.96 | mm | 0.16 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.41 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 27.27 deg, position 2 | 20.6 | mm | 0.412 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 26.94 | mm | 0.108 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.67 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 16.3616), `ih_2` (calculated 19.6537), `ih_3` (calculated
  22.0744): the printed height is that without distortion.
