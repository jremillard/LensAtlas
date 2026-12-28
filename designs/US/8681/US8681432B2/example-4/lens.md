# Zoom lens, 11 elements, 18.17 to 69.05 mm, f/2.89 to 5.94

- lens: US8681432B2/example-4
- source: US8681432B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.17 to 69.05
- f_number: 2.89 to 5.94
- half_field_deg: 33.37 to 11.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 11 elements and 5 aspheric surfaces. The focal length is 18.17 to 69.05 mm
at f/2.89 to 5.94, with a half field of 33.37 to 11.14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 18.17 | 2.89 | 33.37 | 0.47 | 23.06 | 13.26 | 5.38 |
| 2 | 35.35 | 4.58 | 20.75 | 0.86 | 8.94 | 32.23 | 2.21 |
| 3 | 69.05 | 5.94 | 11.14 | 13.54 | 0.93 | 46.37 | 1.12 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 326.011 | 1.9 | 1.84666 / 23.8 | element 1 |
| 2 | 71.099 | 3.06 | 1.7725 / 49.6 | element 2 |
| 3 | -8292.749 | 0.17 | air |  |
| 4 | 58.39 | 2.99 | 1.7725 / 49.6 | element 3 |
| 5 | 1267.702 | d5 | air |  |
| 6 | 1350.283 | 1.5 | 1.854 / 40.4 | element 4, asphere |
| 7 | 16.28 | 6 | air | asphere |
| 8 | -57.041 | 1.04 | 1.6968 / 55.5 | element 5 |
| 9 | 84.563 | 0.06 | air |  |
| 10 | 27.402 | 0 | air |  |
| 11 | 27.402 | 0 | air |  |
| 12 | 27.426 | 2.54 | 1.94595 / 18 | element 6 |
| 13 | 72.354 | d13 | air |  |
| 14 | 17.991 | 2.81 | 1.854 / 40.4 | element 7, asphere |
| 15 | 174.096 | 0.14 | air | asphere |
| 16 | 13.656 | 4.31 | 1.7725 / 49.6 | element 8 |
| 17 | -1213.432 | 0.58 | 1.80518 / 25.5 | element 9 |
| 18 | 8.817 | 1.62 | air |  |
| 19 | -339.608 | 2.19 | 1.56907 / 71.3 | element 10 |
| 20 | -36.651 | 1.24 | air |  |
| 21 | infinity | d21 | air | stop |
| 22 | 95.177 | 5.75 | 1.55332 / 71.7 | element 11 |
| 23 | -51.473 | d23 | air | asphere |
| 24 | infinity | 2.3 | 1.51633 / 64.1 |  |
| 25 | infinity | 1.47 | air |  |
| 26 | infinity | 1.47 | 1.51633 / 64.1 |  |
| 27 | infinity | 0.73 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 2658.91 | -7.62168E-06 | 1.42295E-08 | 0 | 0 |
| 7 | 0.18479 | -8.63604E-06 | 1.3006E-09 | -4.06805E-10 | 1.6121E-12 |
| 14 | -0.00820846 | -1.11343E-05 | -1.99977E-08 | 7.05572E-10 | -3.92137E-12 |
| 15 | 188.011 | 9.89225E-08 | 2.88524E-08 | 0 | 0 |
| 23 | 5.08936 | 1.45132E-06 | 1.02009E-09 | -3.61854E-11 | 2.95969E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.17 | mm | 0.0727 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.73 | mm | 0.00909 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.37 deg, position 1 | 11.97 | mm | 0.239 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 35.35 | mm | 0.141 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.73 | mm | 0.0177 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.75 deg, position 2 | 13.39 | mm | 0.268 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 69.05 | mm | 0.276 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.73 | mm | 0.0345 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.14 deg, position 3 | 13.6 | mm | 0.272 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 10.6231), `ih_2` (calculated 12.9676): the printed height
  is that without distortion.
