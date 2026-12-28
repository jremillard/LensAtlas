# Zoom lens, 11 elements, 4.34 to 70.83 mm, f/2.93 to 5.76

- lens: US8416505B2/example-1
- source: US8416505B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.34 to 70.83
- f_number: 2.93 to 5.76
- half_field_deg: 42.79 to 3.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 11 elements and 3 aspheric surfaces. The focal length is 4.34 to 70.83 mm at f/2.93 to
5.76, with a half field of 42.79 to 3.07 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.34 | 2.93 | 42.79 | 0.46 | 15.75 | 3.21 | 0.82 | 2 | 0.54 |
| 2 | 13.16 | 4.45 | 15.675 | 8.23 | 7.58 | 3.74 | 6.3 | 2.49 | 0.44 |
| 3 | 70.83 | 5.76 | 3.07 | 21.65 | 0.54 | 4 | 10.81 | 1.5 | 0.62 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.178 | 0.83 | 1.801 / 34.97 | element 1 |
| 2 | 18.031 | 3 | 1.497 / 81.54 | element 2 |
| 3 | 170.79 | 0.15 | air |  |
| 4 | 19.566 | 2.23 | 1.497 / 81.54 | element 3 |
| 5 | 101.299 | d5 | air |  |
| 6 | 11894.827 | 0.4 | 1.883 / 40.76 | element 4 |
| 7 | 5.702 | 2.37 | air |  |
| 8 | -23.961 | 0.4 | 1.72916 / 54.68 | element 5 |
| 9 | 16.197 | 0.2 | air |  |
| 10 | 10.678 | 1.13 | 1.94595 / 17.98 | element 6 |
| 11 | 39.196 | d11 | air |  |
| 12 | infinity | 0.66 | air | stop |
| 13 | 6.275 | 2.98 | 1.58313 / 59.38 | element 7, asphere |
| 14 | -18.669 | 0.78 | air | asphere |
| 15 | 20.888 | 0.4 | 1.90366 / 31.31 | element 8 |
| 16 | 4.562 | 2.79 | 1.51633 / 64.14 | element 9 |
| 17 | -7.103 | d17 | air |  |
| 18 | -6.039 | 0.4 | 1.51633 / 64.14 | element 10 |
| 19 | 8.557 | d19 | air |  |
| 20 | 136.416 | 2.34 | 1.53071 / 55.6 | element 11 |
| 21 | -6.448 | d21 | air | asphere |
| 22 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.4 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -7.53708E-04 | -2.07762E-05 | -1.93232E-06 |
| 14 | 0 | 2.83429E-04 | -2.64067E-05 | -1.88441E-06 |
| 21 | 0 | 1.07927E-03 | -1.41822E-05 | 4.15097E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.34 | mm | 0.0174 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 13.16 | mm | 0.0526 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 70.83 | mm | 0.283 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
