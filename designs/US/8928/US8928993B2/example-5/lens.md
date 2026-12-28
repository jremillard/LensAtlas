# Zoom lens, 9 elements, 5.04 to 24.45 mm, f/2.04 to 3.11

- lens: US8928993B2/example-5
- source: US8928993B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.04 to 24.45
- f_number: 2.04 to 3.11
- half_field_deg: 38.24 to 8.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 9 elements and 6 aspheric surfaces. The focal length is 5.04 to 24.45 mm at f/2.04 to
3.11, with a half field of 38.24 to 8.89 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d8 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.04 | 2.04 | 38.245 | 0.3 | 22.73 | 4.18 | 2.8 |
| 2 | 10.88 | 2.47 | 20.025 | 5.8 | 7.74 | 4.99 | 6.12 |
| 3 | 24.45 | 3.11 | 8.895 | 16.48 | 1.45 | 10.33 | 7.83 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.558 | 2.52 | 1.437 / 95.1 | element 1 |
| 2 | -350 | d2 | air |  |
| 3 | 227.639 | 0.5 | 1.883 / 40.76 | element 2 |
| 4 | 7.929 | 3.69 | air |  |
| 5 | -28.111 | 0.5 | 1.883 / 40.76 | element 3, asphere |
| 6 | 42.109 | 0.2 | air | asphere |
| 7 | 18.962 | 1.7 | 1.92286 / 20.88 | element 4 |
| 8 | -110.652 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 7.986 | 2 | 1.7432 / 49.34 | element 5, asphere |
| 11 | -688.203 | 0.1 | air | asphere |
| 12 | 8.665 | 2.1 | 1.883 / 40.76 | element 6 |
| 13 | 103.576 | 0.4 | 1.84666 / 23.78 | element 7 |
| 14 | 4.659 | 2.2 | air |  |
| 15 | 7 | 1.1 | 1.497 / 81.61 | element 8 |
| 16 | 8.673 | d16 | air | asphere |
| 17 | 10.874 | 1.8 | 1.52542 / 55.78 | element 9, asphere |
| 18 | 138.834 | d18 | air |  |
| 19 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 8.99939E-05 | -7.31309E-07 | 0 |
| 6 | 0 | 8.66142E-05 | -1.3766E-06 | 0 |
| 10 | 0 | -1.61669E-04 | -1.88985E-06 | -3.85013E-08 |
| 11 | 0 | 2.30075E-05 | -3.97947E-07 | 0 |
| 16 | 0 | 2.17691E-04 | 7.02441E-06 | -3.73778E-07 |
| 17 | 0 | -1.14736E-04 | 4.29259E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.04 | mm | 0.0202 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 10.88 | mm | 0.0435 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 24.45 | mm | 0.0978 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
