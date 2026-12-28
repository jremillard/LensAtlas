# Zoom lens, 11 elements, 5.11 to 27.72 mm, f/3.8 to 6

- lens: US8654447B2/example-2
- source: US8654447B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.11 to 27.72
- f_number: 3.8 to 6
- half_field_deg: 42.05 to 7.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image stabilization zoom lens". It has 11
elements and 9 aspheric surfaces. The focal length is 5.11 to 27.72 mm at f/3.8 to 6, with a half
field of 42.05 to 7.71 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d12 | d13 | d18 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.11 | 3.8 | 42.05 | 0.99 | 7.87 | 11.21 | 2.54 | 1.99 |
| 2 | 12 | 5.73 | 17.38 | 4.75 | 4.11 | 6.07 | 3.03 | 6.64 |
| 3 | 27.72 | 6 | 7.71 | 7.94 | 0.92 | 0.93 | 3.37 | 11.43 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.036 | 0.7 | 2.00069 / 25.46 | element 1 |
| 2 | 11.062 | 1.94 | air |  |
| 3 | infinity | 8.17 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 14.487 | 2.66 | 1.6935 / 53.2 | element 2, asphere |
| 6 | -13.507 | -0.5 | air | asphere |
| 7 | infinity | d7 | air |  |
| 8 | -12.656 | 0.7 | 1.77377 / 47.17 | element 3, asphere |
| 9 | 61.29 | 0.34 | air | asphere |
| 10 | -68.835 | 1.12 | 1.94595 / 17.98 | element 4 |
| 11 | -14.494 | 0.5 | 1.7725 / 49.6 | element 5 |
| 12 | 17.29 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 9.906 | 2.7 | 1.4965 / 81.53 | element 6, asphere |
| 15 | -16.014 | 0.2 | air | asphere |
| 16 | 9.235 | 2.06 | 1.497 / 81.61 | element 7 |
| 17 | 210.938 | 0.5 | 1.60342 / 38.03 | element 8 |
| 18 | 23.872 | d18 | air |  |
| 19 | 20.906 | 0.5 | 1.90366 / 31.32 | element 9 |
| 20 | 4.51 | 2.11 | 1.497 / 81.61 | element 10 |
| 21 | 9.36 | d21 | air | asphere |
| 22 | 15.961 | 2.25 | 1.53071 / 55.6 | element 11, asphere |
| 23 | -20.066 | 4.44 | air | asphere |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.5 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -5.33049E-05 | -8.78355E-07 | 7.00933E-08 | -2.92194E-09 |
| 6 | 0 | 1.098E-04 | -2.10331E-07 | 3.47631E-08 | -2.20072E-09 |
| 8 | 0 | 2.12359E-04 | -1.43073E-05 | 2.17913E-06 | -8.19098E-08 |
| 9 | 0 | -1.29404E-06 | -3.49457E-05 | 5.77659E-06 | -2.36586E-07 |
| 14 | 0 | -1.66309E-04 | -7.8932E-07 | 3.67215E-08 | -6.71321E-10 |
| 15 | 0 | 1.09962E-04 | -9.99558E-07 | 5.95137E-08 | -8.32521E-10 |
| 21 | 0 | 3.21183E-04 | 0 | 0 | 0 |
| 22 | 0 | 4.16527E-04 | -8.97402E-06 | -3.55028E-07 | 3.16309E-08 |
| 23 | 0 | 5.55075E-04 | -1.39024E-05 | -6.00202E-07 | 4.62669E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.11 | mm | 0.0204 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 27.72 | mm | 0.111 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
