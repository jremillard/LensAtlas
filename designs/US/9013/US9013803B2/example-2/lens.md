# Zoom lens, 11 elements, 3.96 to 75.92 mm, f/2.83 to 6.97

- lens: US9013803B2/example-2
- source: US9013803B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.96 to 75.92
- f_number: 2.83 to 6.97
- half_field_deg: 38.12 to 2.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 11 elements and 10 aspheric surfaces. The focal length is 3.96 to 75.92 mm at
f/2.83 to 6.97, with a half field of 38.12 to 2.21 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d20 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.96 | 2.83 | 38.125 | 0.5 | 13.485 | 1.9 | 1.905 | 2.86 |
| 2 | 17.36 | 5.13 | 9.385 | 8.05 | 5.53 | 4.17 | 8.99 | 1.46 |
| 3 | 75.92 | 6.97 | 2.205 | 14.94 | 0.55 | 4.16 | 14.94 | 0.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.41 | 0.5 | 1.902 / 25.1 | element 1 |
| 2 | 18.176 | 0.19 | air |  |
| 3 | 12.109 | 4.05 | 1.497 / 81.54 | element 2, asphere |
| 4 | -43.53 | d4 | air | asphere |
| 5 | -42.151 | 0.4 | 1.91082 / 35.25 | element 3 |
| 6 | 5.93 | 1.6 | air |  |
| 7 | infinity | 6.7 | 2.001 / 29.13 |  |
| 8 | infinity | 0.48 | air |  |
| 9 | -13.979 | 0.5 | 1.497 / 81.54 | element 4, asphere |
| 10 | 9.383 | 0.4 | air | asphere |
| 11 | 15.609 | 1.42 | 1.94595 / 17.98 | element 5 |
| 12 | infinity | d12 | air |  |
| 13 | infinity | 0 | air | stop |
| 14 | 5.133 | 2.11 | 1.6779 / 54.89 | element 6, asphere |
| 15 | -16.676 | 0.1 | air | asphere |
| 16 | 10.46 | 1.65 | 1.59282 / 68.63 | element 7 |
| 17 | -8 | 0.4 | 1.91082 / 35.25 | element 8 |
| 18 | 3.516 | 0.28 | air |  |
| 19 | 4.477 | 1.68 | 1.53071 / 55.69 | element 9, asphere |
| 20 | -16.826 | d20 | air | asphere |
| 21 | -24.315 | 0.42 | 1.51742 / 52.43 | element 10 |
| 22 | 8.44 | d22 | air |  |
| 23 | -132.545 | 2.5 | 1.53071 / 55.69 | element 11, asphere |
| 24 | -6.084 | d24 | air | asphere |
| 25 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.4 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.6628E-05 | -6.24539E-08 | 1.06168E-09 | 0 |
| 4 | 0 | 2.3813E-05 | 2.0047E-07 | 6.7558E-10 | 0 |
| 9 | 0 | 1.1296E-03 | -6.05523E-05 | 1.82682E-06 | 0 |
| 10 | 0 | 3.85343E-04 | -6.65161E-05 | 2.19675E-06 | 0 |
| 14 | 0 | -2.82961E-04 | 8.19267E-06 | -1.14295E-06 | 0 |
| 15 | 0 | 1.29908E-03 | -4.1676E-05 | 3.07506E-07 | 0 |
| 19 | 0 | 2.30386E-03 | -2.71356E-05 | -4.03388E-06 | 0 |
| 20 | 0 | 4.13501E-04 | 9.81893E-05 | -7.26679E-06 | 0 |
| 23 | 0 | -6.14257E-04 | -4.63315E-05 | 4.63575E-06 | -1.08578E-07 |
| 24 | 0 | 9.39564E-04 | -1.90709E-05 | 1.41302E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.96 | mm | 0.0158 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.125 deg, position 1 | 2.7 | mm | 0.054 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 17.36 | mm | 0.0694 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.385 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 75.92 | mm | 0.304 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.205 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
