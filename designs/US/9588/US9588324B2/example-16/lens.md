# Zoom lens, 13 elements, 12.4 to 35.71 mm, f/1.8 to 2.42

- lens: US9588324B2/example-16
- source: US9588324B2
- example: Example 16, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.4 to 35.71
- f_number: 1.8 to 2.42
- half_field_deg: 45.89 to 16.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 8 aspheric surfaces. The focal length is 12.4 to 35.71 mm at f/1.8 to
2.42, with a half field of 45.89 to 16.8 degrees. The table gives 3 positions.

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
| 1 | 12.4 | 1.8 | 45.89 | 0.5 | 5.13 | 10.6 | 1.21 | 10 |
| 2 | 21.04 | 2.2 | 27.815 | 8.88 | 3.68 | 5.1 | 1.04 | 16.56 |
| 3 | 35.71 | 2.42 | 16.805 | 16.4 | 3.5 | 0.85 | 0.5 | 26.36 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.968 | 1.2 | 1.92286 / 20.88 | element 1 |
| 2 | 31.467 | 6.29 | 1.72916 / 54.68 | element 2 |
| 3 | 214.592 | d3 | air |  |
| 4 | 193.367 | 0.7 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 11.616 | 6.91 | air | asphere |
| 6 | -58.037 | 0.7 | 1.83481 / 42.71 | element 4 |
| 7 | 52.279 | 3.46 | 1.94595 / 17.98 | element 5 |
| 8 | -40.732 | d8 | air |  |
| 9 | -16 | 0.7 | 1.85135 / 40.1 | element 6, asphere |
| 10 | -33.17 | d10 | air |  |
| 11 | infinity | 1.2 | air | stop |
| 12 | 17.935 | 6.55 | 1.7432 / 49.34 | element 7, asphere |
| 13 | -42.043 | 2.39 | air | asphere |
| 14 | 37.515 | 5.57 | 1.58313 / 59.38 | element 8 |
| 15 | -15.643 | 0.7 | 1.92286 / 20.88 | element 9 |
| 16 | 210.16 | 0.68 | air |  |
| 17 | -2190.331 | 0.7 | 1.85135 / 40.1 | element 10 |
| 18 | 31.667 | 5.98 | 1.58313 / 59.38 | element 11 |
| 19 | -16.363 | d19 | air | asphere |
| 20 | -28.878 | 3.95 | 1.94595 / 17.98 | element 12 |
| 21 | -18.301 | 1.92 | air |  |
| 22 | -19.306 | 0.8 | 1.85135 / 40.1 | element 13, asphere |
| 23 | -89.476 | d23 | air | asphere |
| 24 | infinity | 4 | 1.51633 / 64.14 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 1.12228E-05 | -3.01217E-09 | -4.98725E-11 |
| 5 | 0 | -1.11534E-05 | 8.30052E-08 | 0 |
| 9 | 0 | 1.95366E-05 | 1.35081E-07 | 0 |
| 12 | 0 | -1.14615E-05 | 1.46739E-08 | 3.41441E-11 |
| 13 | 0 | 3.51478E-05 | -4.11266E-08 | 0 |
| 19 | 0 | 1.26189E-04 | -1.5792E-07 | 3.27032E-09 |
| 22 | 0 | -7.20692E-05 | -8.40782E-08 | 0 |
| 23 | 0 | -1.02605E-04 | 2.38304E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.89 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 21.04 | mm | 0.0842 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 35.71 | mm | 0.143 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
