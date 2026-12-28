# Zoom lens, 13 elements, 12.4 to 35.71 mm, f/1.8 to 2.42

- lens: US9588324B2/example-2
- source: US9588324B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.4 to 35.71
- f_number: 1.8 to 2.42
- half_field_deg: 45.33 to 16.91
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 7 aspheric surfaces. The focal length is 12.4 to 35.71 mm at f/1.8 to
2.42, with a half field of 45.33 to 16.91 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.4 | 1.8 | 45.33 | 0.5 | 5.85 | 8.85 | 6.16 | 0.5 |
| 2 | 21.04 | 2.2 | 27.74 | 7.82 | 4.34 | 4.39 | 4.39 | 7.52 |
| 3 | 35.71 | 2.42 | 16.91 | 12.47 | 3.5 | 0.85 | 2.15 | 19.43 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.461 | 1.2 | 1.92286 / 20.88 | element 1 |
| 2 | 34.871 | 5.5 | 1.72916 / 54.68 | element 2 |
| 3 | 212.024 | d3 | air |  |
| 4 | 125.211 | 0.7 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 12.98 | 6.48 | air | asphere |
| 6 | -87.24 | 0.7 | 1.83481 / 42.71 | element 4 |
| 7 | 45.311 | 2.54 | 1.94595 / 17.98 | element 5 |
| 8 | -68.155 | d8 | air |  |
| 9 | -16 | 0.7 | 1.85135 / 40.1 | element 6, asphere |
| 10 | -33.17 | d10 | air |  |
| 11 | infinity | 1.2 | air | stop |
| 12 | 20.025 | 6.73 | 1.7432 / 49.34 | element 7, asphere |
| 13 | -29.647 | 0.5 | air | asphere |
| 14 | 34.325 | 5.64 | 1.51633 / 64.14 | element 8 |
| 15 | -16.45 | 0.7 | 1.84666 / 23.78 | element 9 |
| 16 | 109.609 | 4.79 | air |  |
| 17 | 71.118 | 0.7 | 1.85135 / 40.1 | element 10 |
| 18 | 22.294 | 5.06 | 1.58313 / 59.38 | element 11 |
| 19 | -18.928 | d19 | air | asphere |
| 20 | -24.408 | 2.35 | 1.94595 / 17.98 | element 12 |
| 21 | -17.482 | 3.31 | air |  |
| 22 | -16 | 0.8 | 1.85135 / 40.1 | element 13 |
| 23 | -70.838 | d23 | air | asphere |
| 24 | infinity | 4 | 1.51633 / 64.14 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 1.02369E-05 | -2.18429E-08 | 3.90403E-12 |
| 5 | 0 | 3.19622E-08 | 6.95961E-08 | 0 |
| 9 | 0 | 1.79252E-05 | 5.52627E-08 | 0 |
| 12 | 0 | -1.51621E-05 | 4.21766E-08 | -4.85331E-11 |
| 13 | 0 | 3.2475E-05 | -3.63363E-08 | 0 |
| 19 | 0 | 7.92854E-05 | 8.94951E-08 | 2.0129E-09 |
| 23 | 0 | -2.79752E-05 | 2.03247E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.33 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 21.04 | mm | 0.0842 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 35.71 | mm | 0.143 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
