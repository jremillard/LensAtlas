# Zoom lens, 18 elements, 24.72 to 67.87 mm, f/2.91

- lens: US10353171B2/example-2
- source: US10353171B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 67.87
- f_number: 2.91
- half_field_deg: 41.19 to 17.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including same". It has 18 elements and 6 aspheric surfaces. The focal length is 24.72 to 67.87 mm
at f/2.91, with a half field of 41.19 to 17.68 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d25 | d27 | d29 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 2.91 | 41.19 | 0.7 | 16.79 | 1.63 | 9.9 | 0.91 | 18.27 |
| 2 | 47.12 | 2.91 | 24.66 | 14.03 | 5.47 | 1.82 | 9.72 | 11.81 | 22.71 |
| 3 | 67.87 | 2.91 | 17.68 | 27.17 | 2.37 | 0.96 | 10.57 | 14.9 | 26.93 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 457.815 | 2.1 | 1.84666 / 23.8 | element 1 |
| 2 | 102.115 | 6.44 | 1.7725 / 49.6 | element 2 |
| 3 | 1437.112 | 0.15 | air |  |
| 4 | 58.311 | 7.34 | 1.7725 / 49.6 | element 3 |
| 5 | 182.081 | d5 | air |  |
| 6 | 156.913 | 1.8 | 1.854 / 40.4 | element 4, asphere |
| 7 | 19.258 | 9.93 | air | asphere |
| 8 | -40.599 | 1 | 1.53775 / 74.7 | element 5 |
| 9 | 25.229 | 6.7 | 1.85478 / 24.8 | element 6 |
| 10 | -75.996 | 3.99 | air |  |
| 11 | -27.96 | 1.55 | 1.51742 / 52.4 | element 7 |
| 12 | -22.614 | 0.9 | 2.001 / 29.1 | element 8 |
| 13 | -44.959 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 26.6 | 3.79 | 1.43875 / 94.9 | element 9 |
| 16 | 76.837 | 0.15 | air |  |
| 17 | 26.884 | 1 | 1.883 / 40.8 | element 10 |
| 18 | 15.319 | 10.32 | 1.61881 / 63.9 | element 11 |
| 19 | -79.194 | 0.96 | air | asphere |
| 20 | -101.307 | 0.9 | 1.72047 / 34.7 | element 12 |
| 21 | 20.34 | 3.68 | 2.001 / 29.1 | element 13 |
| 22 | 41.892 | 3.51 | air |  |
| 23 | 28.473 | 0.9 | 2.001 / 29.1 | element 14 |
| 24 | 17.666 | 9.43 | 1.72916 / 54.7 | element 15 |
| 25 | -26.848 | d25 | air | asphere |
| 26 | 61.322 | 0.8 | 1.83481 / 42.7 | element 16 |
| 27 | 23.239 | d27 | air |  |
| 28 | -25.127 | 1.5 | 1.854 / 40.4 | element 17, asphere |
| 29 | -69.764 | d29 | air | asphere |
| 30 | -44.62 | 3.96 | 2.001 / 29.1 | element 18 |
| 31 | -28.914 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.41095E-06 | 3.45657E-08 | -1.07605E-10 | 1.58603E-13 | -8.57988E-17 |
| 7 | 0 | -7.83038E-06 | 1.45488E-08 | 9.28901E-11 | -5.25682E-13 | 0 |
| 19 | 0 | 2.38855E-05 | -1.01986E-08 | -1.01928E-11 | 4.97492E-14 | 0 |
| 25 | 0 | 2.75519E-05 | -3.8174E-08 | 2.22228E-11 | 7.70144E-15 | 0 |
| 28 | 0 | 8.71027E-06 | -7.1128E-07 | 2.97814E-09 | -9.93103E-12 | -3.41237E-14 |
| 29 | 0 | 7.65026E-06 | -5.84476E-07 | 3.80156E-09 | -1.61546E-11 | 2.91996E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.27 | mm | 0.0731 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.19 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 47.12 | mm | 0.188 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.71 | mm | 0.0908 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.66 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 67.87 | mm | 0.271 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 26.93 | mm | 0.108 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.68 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 20.9015), `ih_3` (calculated 22.2102): the printed height
  is that without distortion.
