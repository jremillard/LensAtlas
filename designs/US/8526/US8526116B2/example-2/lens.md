# Zoom lens, 12 elements, 5.04 to 48.69 mm, f/4 to 6.99

- lens: US8526116B2/example-2
- source: US8526116B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.04 to 48.69
- f_number: 4 to 6.99
- half_field_deg: 40.27 to 4.61
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens with bent optical path and image
pickup apparatus using the same". It has 12 elements and 8 aspheric surfaces. The focal length is
5.04 to 48.69 mm at f/4 to 6.99, with a half field of 40.27 to 4.61 degrees. The table gives 3
positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 | d15 | d20 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.04 | 4 | 40.275 | 0.3 | 13.97 | 6.6 | 8.45 | 0.73 |
| 2 | 14.72 | 6.49 | 14.93 | 6.33 | 7.94 | 1.58 | 9.57 | 4.62 |
| 3 | 48.69 | 6.99 | 4.61 | 13.97 | 0.3 | 0.4 | 3.88 | 11.49 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -38.491 | 0.5 | 1.91082 / 35.25 | element 1 |
| 2 | 24.582 | 1.47 | air |  |
| 3 | infinity | 13 | 2.001 / 29.14 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 26.807 | 2.62 | 1.4971 / 81.56 | element 2, asphere |
| 6 | -18.492 | 0.2 | air | asphere |
| 7 | 15.124 | 1.87 | 1.55332 / 71.68 | element 3 |
| 8 | 202.717 | d8 | air |  |
| 9 | 22.779 | 0.35 | 1.80566 / 36.85 | element 4, asphere |
| 10 | 4.742 | 3.76 | air | asphere |
| 11 | -7.842 | 0.77 | 1.55023 / 73.61 | element 5 |
| 12 | -70 | 0.2 | air |  |
| 13 | 25.371 | 1.04 | 1.92286 / 20.88 | element 6 |
| 14 | -34.812 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 6.63 | 2.2 | 1.58313 / 59.38 | element 7, asphere |
| 17 | -136.608 | 2.55 | air | asphere |
| 18 | 25.759 | 0.4 | 1.91082 / 35.25 | element 8 |
| 19 | 4.493 | 3.3 | 1.4971 / 81.56 | element 9 |
| 20 | -11.799 | d20 | air | asphere |
| 21 | -15.313 | 1.05 | 1.58784 / 39.29 | element 10 |
| 22 | -7.675 | 0.4 | 1.883 / 40.76 | element 11 |
| 23 | 37.579 | d23 | air |  |
| 24 | 14.191 | 2 | 1.52542 / 55.78 | element 12, asphere |
| 25 | -19.31 | 0.7 | air |  |
| 26 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.4 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -2.7136E-05 | -1.35516E-06 | 2.99419E-08 | -1.39186E-10 | -4.46089E-12 |
| 6 | 0 | 1.89772E-05 | -1.103E-06 | 1.57845E-08 | 1.7905E-10 | -7.15821E-12 |
| 9 | 0 | 1.47502E-05 | -8.08548E-06 | 0 | 0 | 0 |
| 10 | 0 | -4.48141E-04 | -2.2411E-05 | -5.55792E-07 | -9.67179E-08 | 0 |
| 16 | 0 | -2.76758E-04 | -2.17307E-07 | -1.19918E-06 | 1.15396E-07 | -5.46985E-09 |
| 17 | 0 | 1.00226E-04 | -2.86487E-06 | -5.67227E-07 | 9.66144E-08 | -6.30352E-09 |
| 20 | 0 | -8.30132E-06 | 4.62547E-06 | -2.21987E-06 | 1.02141E-07 | 0 |
| 24 | 0 | -4.17529E-04 | 1.93617E-05 | -5.5716E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.04 | mm | 0.0202 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 14.72 | mm | 0.0589 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 48.69 | mm | 0.195 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
