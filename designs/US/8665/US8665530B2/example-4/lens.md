# Zoom lens, 10 elements, 6.29 to 13.84 mm, f/3.41 to 4.58

- lens: US8665530B2/example-4
- source: US8665530B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.29 to 13.84
- f_number: 3.41 to 4.58
- half_field_deg: 33.31 to 14.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 10 elements and 8 aspheric surfaces. The focal length is 6.29 to 13.84 mm at f/3.41 to
4.58, with a half field of 33.31 to 14.95 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d19 | d21 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.29 | 3.41 | 33.315 | 0.3 | 5.44 | 4.13 | 4.38 | 2.09 | 0.823902 |
| 2 | 10.64 | 4.28 | 19.465 | 2.5 | 3.25 | 2.02 | 3.82 | 4.76 | 0.785901 |
| 3 | 18 | 4.62 | 11.465 | 5.44 | 0.3 | 1.2 | 3.37 | 6.03 | 0.861747 |
| 4 | 8.18 | 3.77 | 25.165 | 1.52 | 4.23 | 3.22 | 4.22 | 3.17 | 0.793554 |
| 5 | 13.84 | 4.58 | 14.95 | 3.81 | 1.93 | 1.33 | 3.82 | 5.45 | 0.776092 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 189.831 | 0.7 | 1.92286 / 20.88 | element 1 |
| 3 | 10.344 | 1.26 | air |  |
| 4 | infinity | 7.28 | 1.84666 / 23.78 |  |
| 5 | infinity | 0.2 | air |  |
| 6 | 11.133 | 1.77 | 1.77377 / 47.17 | element 2, asphere |
| 7 | -17.292 | d7 | air |  |
| 8 | -19.873 | 0.5 | 1.883 / 40.76 | element 3 |
| 9 | 14.012 | 0.51 | air |  |
| 10 | -32.112 | 0.5 | 1.804 / 46.57 | element 4 |
| 11 | 8.075 | 1.16 | 1.94595 / 17.98 | element 5 |
| 12 | 29.464 | d12 | air |  |
| 13 | 12.769 | 0.9 | 1.55332 / 71.68 | element 6, asphere |
| 14 | infinity | 0.4 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 4.805 | 2.47 | 1.61881 / 63.85 | element 7, asphere |
| 17 | -7.75 | 0.61 | air | asphere |
| 18 | 15.485 | 0.51 | 1.84666 / 23.78 | element 8 |
| 19 | 3.9 | d19 | air |  |
| 20 | 51.356 | 0.6 | 1.63493 / 23.9 | element 9, asphere |
| 21 | 7.451 | d21 | air | asphere |
| 22 | 68.32 | 1.78 | 1.63493 / 23.9 | element 10, asphere |
| 23 | -8.864 | 0 | air | asphere |
| 24 | infinity | 0.3 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -1.548 | -2.61396E-05 | -1.27932E-06 | 1.94027E-08 |
| 13 | 0 | -8.81824E-05 | -1.41002E-05 | 0 |
| 16 | -0.992 | -1.17964E-04 | 3.03532E-05 | 0 |
| 17 | -5 | 8.05435E-04 | 0 | 0 |
| 20 | 0 | -6.92507E-05 | 0 | 0 |
| 21 | 0 | -1.65965E-04 | 2.64891E-05 | 2.17819E-06 |
| 22 | 0 | 7.75246E-04 | 3.31851E-05 | 0 |
| 23 | 0 | 2.23602E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.29 | mm | 0.0252 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 10.64 | mm | 0.0426 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 18 | mm | 0.072 | printed | TABLE-US-00004 or the text next to it |
| f_4 | focal length | position 4 | 8.18 | mm | 0.0327 | printed | TABLE-US-00004 or the text next to it |
| f_5 | focal length | position 5 | 13.84 | mm | 0.0554 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
