# Zoom lens, 15 elements, 14.28 to 147.01 mm, f/4.08 to 5.77

- lens: US8238035B2/example-2
- source: US8238035B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.28 to 147.01
- f_number: 4.08 to 5.77
- half_field_deg: 40.2 to 4.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 15 elements and 5 aspheric surfaces. The focal length is 14.28 to 147.01 mm at
f/4.08 to 5.77, with a half field of 40.2 to 4.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d16 | d21 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14.28 | 4.08 | 40.2 | 0.5 | 2.143 | 14.915 | 3.121 | 7.972 | 13.311 |
| 2 | 45.73 | 5.01 | 13.7 | 23.464 | 2.672 | 6.807 | 1.808 | 3.145 | 31.519 |
| 3 | 147.01 | 5.77 | 4.4 | 42.341 | 4.96 | 1.588 | 1.2 | 0.81 | 50.022 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.164 | 2.1 | 1.8 / 29.84 | element 1 |
| 2 | 42.751 | 0.2 | air |  |
| 3 | 41.65 | 7.1 | 1.497 / 81.54 | element 2 |
| 4 | -243.697 | 0.15 | air |  |
| 5 | 40.836 | 3.7 | 1.618 / 63.33 | element 3 |
| 6 | 73.404 | d6 | air |  |
| 7 | 150.882 | 0.1 | 1.5218 / 51.16 | element 4, asphere |
| 8 | 124.799 | 1.2 | 1.883 / 40.8 | element 5 |
| 9 | 12.08 | 4.009 | air |  |
| 10 | -23.277 | 0.9 | 1.7725 / 49.6 | element 6 |
| 11 | 33.739 | 0.2 | air |  |
| 12 | 24.195 | 3.7 | 1.84666 / 23.78 | element 7 |
| 13 | -24.762 | d13 | air |  |
| 14 | -15.321 | 0.9 | 1.72916 / 54.68 | element 8 |
| 15 | -70.585 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 15.867 | 5 | 1.59201 / 67.02 | element 9, asphere |
| 18 | -46.84 | 0.15 | air | asphere |
| 19 | 22.584 | 3.7 | 1.618 / 63.33 | element 10 |
| 20 | -132.885 | 0.9 | 1.85026 / 32.27 | element 11 |
| 21 | 15.736 | d21 | air |  |
| 22 | 15.981 | 5.5 | 1.497 / 81.54 | element 12, asphere |
| 23 | -18.389 | 0.2 | air | asphere |
| 24 | -93.625 | 7.121 | 1.53172 / 48.84 | element 13 |
| 25 | -10.087 | 1.2 | 1.83481 / 42.71 | element 14 |
| 26 | 14.591 | 4 | 1.71736 / 29.52 | element 15 |
| 27 | -180.484 | d27 | air |  |
| 28 | infinity | 4.082 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 2.6448E-05 | -4.4129E-07 | 4.8858E-09 | -1.8849E-11 |
| 17 | -0.6889 | -2.1087E-05 | 1.2141E-07 | 9.1046E-12 | -4.2408E-14 |
| 18 | -12.3523 | -6.3481E-06 | 1.7798E-07 | 1.1496E-11 | 1.1345E-13 |
| 22 | 0 | -2.1321E-05 | 7.3064E-08 | 1.036E-11 | 1.0706E-13 |
| 23 | 0 | 4.1435E-05 | -4.2885E-08 | -1.1561E-11 | -1.068E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.28 | mm | 0.0571 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.2 deg, position 1 | 10.67 | mm | 0.213 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 45.73 | mm | 0.183 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 147.01 | mm | 0.588 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
