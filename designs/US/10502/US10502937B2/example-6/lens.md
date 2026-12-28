# Zoom lens, 14 elements, 3.78 to 54.613 mm, f/1.63 to 3.75

- lens: US10502937B2/example-6
- source: US10502937B2
- example: Example 6, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.78 to 54.613
- f_number: 1.63 to 3.75
- half_field_deg: 48 to 3.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Variable magnification optical system and image
pickup apparatus using the same". It has 14 elements and 8 aspheric surfaces. The focal length is
3.78 to 54.613 mm at f/1.63 to 3.75, with a half field of 48 to 3.95 degrees. The table gives 3
positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d19 | d21 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.78 | 1.632 | 48 | 0.603 | 36.926 | 24.308 | 1.799 | 10.109 | 3.499527 |
| 2 | 13.74 | 2.5 | 15.2 | 21.848 | 15.681 | 10.064 | 6.269 | 19.883 | 3.500333 |
| 3 | 54.613 | 3.75 | 3.95 | 36.537 | 0.992 | 1.292 | 22.454 | 12.47 | 3.502493 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 160.145 | 1.4 | 1.8 / 29.84 | element 1 |
| 2 | 32.5 | 9.17 | 1.497 / 81.54 | element 2 |
| 3 | 847.88 | 0.15 | air |  |
| 4 | 41.118 | 5.42 | 1.883 / 40.76 | element 3 |
| 5 | 324.195 | d5 | air |  |
| 6 | 307.32 | 0.8 | 1.755 / 52.32 | element 4 |
| 7 | 10.35 | 6.112 | air |  |
| 8 | -54.466 | 0.7 | 1.8208 / 42.71 | element 5, asphere |
| 9 | 16.731 | 2.792 | air | asphere |
| 10 | -35.832 | 1.504 | 2.001 / 29.13 | element 6 |
| 11 | -86.581 | 0.15 | air |  |
| 12 | 74.375 | 2.8 | 2.00069 / 25.46 | element 7 |
| 13 | -34.468 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 15.689 | 3.7 | 1.8061 / 40.88 | element 8, asphere |
| 16 | -823.175 | 2.682 | air | asphere |
| 17 | 27.87 | 0.549 | 2.0033 / 28.27 | element 9 |
| 18 | 9.161 | 6.213 | 1.59282 / 68.63 | element 10 |
| 19 | -52.888 | d19 | air |  |
| 20 | -60.286 | 0.55 | 1.497 / 81.54 | element 11, asphere |
| 21 | 10.8 | d21 | air | asphere |
| 22 | 10.697 | 5.7 | 1.497 / 81.54 | element 12, asphere |
| 23 | -25.946 | 1 | air | asphere |
| 24 | 207.06 | 0.5 | 2.001 / 29.13 | element 13 |
| 25 | 8.7 | 5.3 | 1.741 / 52.64 | element 14 |
| 26 | -19.281 | 1 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | 1.7269E-04 | -4.9963E-06 | 5.4713E-08 | -2.7019E-10 | 2.7246E-13 |
| 9 | 0 | 4.4452E-05 | -4.9766E-06 | 5.7002E-08 | -2.6888E-10 | 1.5129E-13 |
| 15 | 0 | -1.6223E-05 | 8.2504E-08 | -5.5426E-10 | 7.4366E-12 | 0 |
| 16 | 0 | 1.873E-05 | 9.2568E-08 | -3.3102E-10 | 5.4108E-12 | 0 |
| 20 | 0 | 6.7698E-05 | -3.6946E-06 | 6.8717E-08 | -1.1558E-10 | 0 |
| 21 | 0 | 1.6916E-05 | -4.2381E-06 | 2.7232E-08 | 1.0014E-09 | 0 |
| 22 | 0 | -1.4544E-06 | 8.5123E-07 | -4.1792E-08 | 4.5516E-10 | 0 |
| 23 | 0 | 3.6019E-04 | -2.3466E-06 | -1.3355E-08 | 4.7183E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.78 | mm | 0.0151 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.83 | mm | 0.0193 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 48.0 deg, position 1 | 3.9 | mm | 0.078 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 13.74 | mm | 0.055 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.83 | mm | 0.0193 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 54.613 | mm | 0.218 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.83 | mm | 0.0273 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
