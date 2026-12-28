# Zoom lens, 8 elements, 3.43 to 12 mm, f/2.83 to 4.58

- lens: US10809505B2/example-5
- source: US10809505B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.43 to 12
- f_number: 2.83 to 4.58
- half_field_deg: 65.61 to 17.66
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 6 aspheric surfaces. The focal length is 3.43 to 12 mm at f/2.83 to
4.58, with a half field of 65.61 to 17.66 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 3.43 | 2.83 | 65.605 | 23.15 | 2.45 | 3.81 |
| 2 | 6.42 | 3.46 | 33.335 | 9.21 | 5.46 | 4.13 |
| 3 | 12 | 4.58 | 17.655 | 1.5 | 11.78 | 3.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.592 | 1.2 | 1.883 / 40.76 | element 1 |
| 2 | 9.004 | 7.06 | air |  |
| 3 | -37.634 | 1 | 1.72916 / 54.68 | element 2 |
| 4 | 14.488 | 2 | air |  |
| 5 | 16.122 | 3 | 1.92286 / 18.9 | element 3 |
| 6 | 35.733 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 7.403 | 3.27 | 1.7432 / 49.34 | element 4, asphere |
| 9 | 172.057 | 0.73 | air | asphere |
| 10 | 22.593 | 0.8 | 1.90366 / 31.32 | element 5 |
| 11 | 5 | 2.3 | 1.497 / 81.61 | element 6 |
| 12 | -12.266 | d12 | air |  |
| 13 | 10.749 | 0.8 | 1.53071 / 55.69 | element 7, asphere |
| 14 | 5.4 | d14 | air | asphere |
| 15 | 10.027 | 1.31 | 1.53071 / 55.69 | element 8, asphere |
| 16 | 35.824 | 1.5 | air | asphere |
| 17 | infinity | 1.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.51 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | 0 | -9.13858E-05 | 4.5339E-07 |
| 9 | 0 | 3.47611E-04 | 1.46303E-06 |
| 13 | 0 | -2.75651E-03 | 9.67312E-05 |
| 14 | 0 | -3.7192E-03 | 8.13209E-05 |
| 15 | 0 | 1.42758E-03 | -3.35558E-05 |
| 16 | 0 | 2.45893E-03 | -1.97898E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.43 | mm | 0.0137 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 65.605 deg, position 1 | 4.01 | mm | 0.0802 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 6.42 | mm | 0.0257 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 12 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
