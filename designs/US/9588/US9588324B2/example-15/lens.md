# Zoom lens, 13 elements, 12.4 to 35.71 mm, f/1.8 to 2.42

- lens: US9588324B2/example-15
- source: US9588324B2
- example: Example 15, TABLE-US-00015 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.4 to 35.71
- f_number: 1.8 to 2.42
- half_field_deg: 45.89 to 16.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 8 aspheric surfaces. The focal length is 12.4 to 35.71 mm at f/1.8 to
2.42, with a half field of 45.89 to 16.86 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d8 | d12 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.4 | 1.8 | 45.89 | 0.5 | 4.19 | 8.74 | 6.42 | 0.5 |
| 2 | 21.04 | 2.2 | 27.55 | 8.92 | 3.95 | 4.28 | 4.16 | 7.62 |
| 3 | 35.71 | 2.42 | 16.855 | 12.72 | 3.5 | 0.85 | 1.12 | 20.72 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.392 | 1.2 | 1.92286 / 20.88 | element 1 |
| 2 | 28.702 | 6.51 | 1.72916 / 54.68 | element 2 |
| 3 | 241.745 | d3 | air |  |
| 4 | 96.396 | 0.7 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 11.676 | 4.42 | air | asphere |
| 6 | 41.677 | 0.7 | 1.85135 / 40.1 | element 4 |
| 7 | 15.694 | 2.45 | 1.94595 / 17.98 | element 5 |
| 8 | 36.533 | d8 | air |  |
| 9 | -68.807 | 1.39 | 1.92286 / 20.88 | element 6 |
| 10 | -28.545 | 0.94 | air |  |
| 11 | -16 | 0.7 | 1.85135 / 40.1 | element 7, asphere |
| 12 | -49.642 | d12 | air |  |
| 13 | infinity | 1.2 | air | stop |
| 14 | 18.434 | 6.67 | 1.7432 / 49.34 | element 8, asphere |
| 15 | -39.884 | 1.65 | air | asphere |
| 16 | 27.347 | 5.8 | 1.61772 / 49.81 | element 9 |
| 17 | -15.853 | 0.7 | 1.92286 / 20.88 | element 10 |
| 18 | 54.043 | 2.48 | air |  |
| 19 | 139.35 | 4.5 | 1.53071 / 55.69 | element 11, asphere |
| 20 | -18.042 | d20 | air | asphere |
| 21 | -42.071 | 3.39 | 1.92286 / 20.88 | element 12 |
| 22 | -20.169 | 2.9 | air |  |
| 23 | -16.69 | 0.8 | 1.85135 / 40.1 | element 13 |
| 24 | -319.86 | d24 | air | asphere |
| 25 | infinity | 4 | 1.51633 / 64.14 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 1.82413E-06 | -3.1804E-09 | -2.89705E-11 |
| 5 | 0 | -3.38058E-06 | 7.71621E-09 | 0 |
| 11 | 0 | 2.94045E-05 | 1.2939E-07 | 0 |
| 14 | 0 | -1.09203E-05 | 3.27818E-08 | 2.32571E-12 |
| 15 | 0 | 3.25035E-05 | -3.94221E-08 | 0 |
| 19 | 0 | -1.88641E-05 | -2.39225E-07 | 0 |
| 20 | 0 | 1.01467E-04 | -1.50773E-07 | 3.16271E-09 |
| 24 | 0 | -3.20227E-05 | 8.74368E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.89 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00015 or the text next to it |
| f_2 | focal length | position 2 | 21.04 | mm | 0.0842 | printed | TABLE-US-00015 or the text next to it |
| f_3 | focal length | position 3 | 35.71 | mm | 0.143 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
