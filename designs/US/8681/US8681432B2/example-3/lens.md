# Zoom lens, 10 elements, 18.15 to 68.98 mm, f/3.01 to 6

- lens: US8681432B2/example-3
- source: US8681432B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.15 to 68.98
- f_number: 3.01 to 6
- half_field_deg: 33.4 to 11.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 10 elements and 4 aspheric surfaces. The focal length is 18.15 to 68.98 mm
at f/3.01 to 6, with a half field of 33.4 to 11.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 18.15 | 3.01 | 33.4 | 3.51 | 24.23 | 19.7 | 6.04 |
| 2 | 35.01 | 4.21 | 21.23 | 11.6 | 10.21 | 35.26 | 3.17 |
| 3 | 68.98 | 6 | 11.15 | 28.63 | 0.29 | 45.34 | 6.52 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.83 | 1.85 | 1.84666 / 23.8 | element 1 |
| 2 | 39.339 | 5.95 | 1.7725 / 49.6 | element 2 |
| 3 | 232.979 | d3 | air |  |
| 4 | 500.821 | 1.62 | 1.883 / 40.8 | element 3 |
| 5 | 16.315 | 7.9 | air |  |
| 6 | -61.217 | 1.22 | 1.6968 / 55.5 | element 4 |
| 7 | 40.459 | 0.44 | air |  |
| 8 | 29.325 | 4.42 | 1.84666 / 23.8 | element 5 |
| 9 | -3565.265 | d9 | air |  |
| 10 | 17.394 | 4.73 | 1.7725 / 49.6 | element 6, asphere |
| 11 | infinity | 0.12 | air | asphere |
| 12 | 22.023 | 3.81 | 1.854 / 40.4 | element 7, asphere |
| 13 | -74.918 | 0.58 | 1.78472 / 25.7 | element 8 |
| 14 | 11.228 | 1.76 | air |  |
| 15 | -57.54 | 2.47 | 1.56907 / 71.3 | element 9 |
| 16 | -24.163 | 1.16 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 84.311 | 4.19 | 1.6779 / 55.3 | element 10, asphere |
| 19 | -89.71 | d19 | air |  |
| 20 | infinity | 2.3 | 1.51633 / 64.1 |  |
| 21 | infinity | 1.47 | 1.51633 / 64.1 |  |
| 22 | infinity | 0.69 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0.664673 | -2.66584E-05 | -1.11672E-07 | 2.13129E-09 | -6.68542E-11 |
| 11 | 27263400000 | 9.35359E-05 | -1.27741E-06 | 0 | 0 |
| 12 | 5.41428 | 3.27539E-06 | -1.4223E-06 | -1.04263E-08 | 0 |
| 18 | 0 | 2.71294E-06 | -1.23055E-09 | 5.69183E-11 | -1.66408E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.15 | mm | 0.0726 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.69 | mm | 0.00907 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.4 deg, position 1 | 11.97 | mm | 0.239 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 35.01 | mm | 0.14 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.69 | mm | 0.0175 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.23 deg, position 2 | 13.6 | mm | 0.272 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 68.98 | mm | 0.276 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.69 | mm | 0.0345 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.15 deg, position 3 | 13.6 | mm | 0.272 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_1` (calculated 0.704007): printed BF 0.69, paraxial focus of the rounded
  table is 0.704.
- **Doubtful value** `ih_1` (calculated 10.7572): the printed height is that without distortion.
