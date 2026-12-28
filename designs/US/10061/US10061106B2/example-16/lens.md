# Zoom lens, 17 elements, 12.36 to 98 mm, f/4.08

- lens: US10061106B2/example-16
- source: US10061106B2
- example: Example 16, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.36 to 98
- f_number: 4.08
- half_field_deg: 41.5 to 6.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 17 elements and 6 aspheric surfaces. The focal length is 12.36 to 98 mm at f/4.08,
with a half field of 41.5 to 6.07 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d23 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 12.36 | 4.08 | 41.5 | 0.8 | 37.38 | 3.28 | 3.97 |
| 2 | 34.63 | 4.08 | 16.855 | 26.73 | 14.09 | 10.98 | 11.93 |
| 3 | 98 | 4.08 | 6.07 | 54.1 | 1.3 | 21.27 | 12.63 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.949 | 2.5 | 1.85478 / 24.8 | element 1 |
| 2 | 68.626 | 7.09 | 1.497 / 81.54 | element 2 |
| 3 | -8377.942 | 0.15 | air |  |
| 4 | 61.585 | 5.04 | 1.497 / 81.54 | element 3 |
| 5 | 177.353 | d5 | air |  |
| 6 | 716.535 | 1.65 | 1.88227 / 37.18 | element 4, asphere |
| 7 | 15.145 | 7.37 | air | asphere |
| 8 | -21.58 | 1 | 1.59282 / 68.62 | element 5 |
| 9 | 36.981 | 4.78 | 2.00069 / 25.46 | element 6 |
| 10 | -38.844 | 1.28 | air |  |
| 11 | -22.082 | 1.2 | 1.83481 / 42.73 | element 7 |
| 12 | -49.197 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 23.676 | 4.56 | 1.58253 / 59.32 | element 8, asphere |
| 15 | -439.208 | 4.9 | air | asphere |
| 16 | 172.588 | 3.04 | 1.497 / 81.54 | element 9 |
| 17 | -41.929 | 0.5 | air |  |
| 18 | 81.016 | 1 | 1.91082 / 35.25 | element 10 |
| 19 | 17.182 | 4.64 | 1.497 / 81.54 | element 11 |
| 20 | -209.248 | 1.2 | air |  |
| 21 | 28.562 | 0.8 | 1.85478 / 24.8 | element 12 |
| 22 | 21.421 | 4.2 | 1.58253 / 59.32 | element 13 |
| 23 | -116.583 | d23 | air | asphere |
| 24 | 287.459 | 0.9 | 1.83481 / 42.73 | element 14 |
| 25 | 11.939 | 2.98 | 1.80809 / 22.76 | element 15 |
| 26 | 19.021 | d26 | air |  |
| 27 | 30 | 1.2 | 2.001 / 29.13 | element 16 |
| 28 | 20.47 | 9.99 | 1.51593 / 64.25 | element 17 |
| 29 | -30.111 | 13.36 | air | asphere |
| 30 | infinity | 4 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | 0 | 2.05267E-07 | 1.11693E-07 | -4.56214E-10 | 7.21619E-13 | 0 | 0 |
| 7 | 0 | -1.92544E-05 | 7.37941E-08 | -2.92949E-11 | 1.49465E-11 | -1.61994E-13 | 5.47982E-16 |
| 14 | 0 | -1.2852E-05 | -7.10602E-08 | 1.20613E-10 | -1.29681E-13 | 0 | 0 |
| 15 | 0 | 8.98467E-06 | -9.15893E-08 | 2.91742E-10 | -8.64068E-13 | 0 | 0 |
| 23 | 0 | 3.1226E-06 | 1.05725E-08 | -8E-11 | 0 | 0 | 0 |
| 29 | 0 | 4.74827E-06 | -4.34195E-08 | 6.9505E-11 | -1.89705E-13 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.36 | mm | 0.0494 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 34.63 | mm | 0.139 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 98 | mm | 0.392 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
