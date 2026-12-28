# Zoom lens, 11 elements, 18.17 to 69.05 mm, f/2.89 to 5.94

- lens: US8681432B2/example-1
- source: US8681432B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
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
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 18.17 | 2.89 | 33.37 | 1.07 | 23.03 | 13.02 | 6.26 |
| 2 | 35.12 | 4.58 | 20.87 | 1.9 | 9.06 | 31.19 | 3.9 |
| 3 | 69.05 | 5.94 | 11.14 | 17.23 | 1.16 | 44.17 | 3.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 421.807 | 1.9 | 1.84666 / 23.8 | element 1 |
| 2 | 78.08 | 3.06 | 1.7725 / 49.6 | element 2 |
| 3 | 6648.973 | 0.17 | air |  |
| 4 | 59.747 | 2.99 | 1.7725 / 49.6 | element 3 |
| 5 | 786.209 | d5 | air |  |
| 6 | 1157.447 | 1.5 | 1.854 / 40.4 | element 4, asphere |
| 7 | 16.239 | 6 | air | asphere |
| 8 | -57.504 | 1.04 | 1.6968 / 55.5 | element 5 |
| 9 | 84.905 | 0.06 | air |  |
| 10 | 27.402 | 2.54 | 1.94595 / 18 | element 6 |
| 11 | 73.574 | d11 | air |  |
| 12 | 17.932 | 2.81 | 1.854 / 40.4 | element 7, asphere |
| 13 | 167.615 | 0.14 | air | asphere |
| 14 | 13.651 | 4.31 | 1.7725 / 49.6 | element 8 |
| 15 | -429.432 | 0.58 | 1.80518 / 25.5 | element 9 |
| 16 | 8.82 | 1.62 | air |  |
| 17 | -339.608 | 2.19 | 1.56907 / 71.3 | element 10 |
| 18 | -36.249 | 1.24 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | 130.589 | 5.75 | 1.55332 / 71.7 | element 11 |
| 21 | -47.989 | d21 | air | asphere |
| 22 | infinity | 2.3 | 1.51633 / 64.1 |  |
| 23 | infinity | 1.47 | air |  |
| 24 | infinity | 1.47 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -7.36552E-06 | 1.33239E-08 | 0 | 0 |
| 7 | 0.175713 | -8.39318E-06 | -1.17953E-08 | -2.75012E-10 | 9.21784E-13 |
| 12 | -0.0540526 | -8.38299E-06 | -4.05095E-08 | 1.06809E-09 | -8.62869E-12 |
| 13 | 132.76 | 3.41582E-06 | 1.28E-08 | 0 | 0 |
| 21 | 6.55609 | 3.0991E-06 | 2.03117E-08 | -1.03594E-10 | 6.24625E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.17 | mm | 0.0727 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.36 | mm | 0.00909 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.37 deg, position 1 | 11.97 | mm | 0.239 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 35.12 | mm | 0.14 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.36 | mm | 0.0176 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.87 deg, position 2 | 13.39 | mm | 0.268 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 69.05 | mm | 0.276 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.36 | mm | 0.0345 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.14 deg, position 3 | 13.6 | mm | 0.272 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 10.6112), `ih_2` (calculated 12.9008): the printed height
  is that without distortion.
