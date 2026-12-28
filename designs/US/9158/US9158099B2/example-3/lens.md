# Zoom lens, 11 elements, 4.41 to 101.7 mm, f/3.2 to 6.9

- lens: US9158099B2/example-3
- source: US9158099B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.41 to 101.7
- f_number: 3.2 to 6.9
- half_field_deg: 45.85 to 2.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 11 elements and 6 aspheric surfaces. The focal length is 4.41 to 101.7 mm at f/3.2 to
6.9, with a half field of 45.85 to 2.16 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.41 | 3.2 | 45.85 | 0.31 | 15.6 | 1.47 | 4.45 | 5.87 |
| 2 | 20.82 | 5.35 | 10.06 | 11.93 | 5.53 | 6.12 | 11.1 | 4.06 |
| 3 | 101.7 | 6.9 | 2.16 | 22.7 | 0.54 | 6.33 | 16.51 | 1.1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.456 | 0.7 | 1.91082 / 35.25 | element 1 |
| 2 | 18.784 | 2.56 | 1.497 / 81.54 | element 2 |
| 3 | infinity | 0.15 | air |  |
| 4 | 17.827 | 2.11 | 1.497 / 81.54 | element 3 |
| 5 | 83.811 | d5 | air |  |
| 6 | 200 | 0.3 | 1.83481 / 42.71 | element 4 |
| 7 | 5.069 | 2.8 | air |  |
| 8 | -9.371 | 0.4 | 1.74156 / 49.21 | element 5, asphere |
| 9 | 23.371 | 0.1 | air | asphere |
| 10 | 15.463 | 1.25 | 1.94595 / 17.98 | element 6 |
| 11 | -50.853 | d11 | air |  |
| 12 | infinity | 0.66 | air | stop |
| 13 | 6.841 | 1.87 | 1.58313 / 59.38 | element 7, asphere |
| 14 | -14.028 | 1.55 | air | asphere |
| 15 | 108.155 | 0.4 | 1.91082 / 35.25 | element 8 |
| 16 | 5.565 | 2.01 | 1.497 / 81.54 | element 9 |
| 17 | -8.603 | d17 | air |  |
| 18 | -23.868 | 0.5 | 1.5311 / 55.91 | element 10 |
| 19 | 10.707 | d19 | air |  |
| 20 | 5407.914 | 1.9 | 1.5311 / 55.91 | element 11, asphere |
| 21 | -8.677 | d21 | air | asphere |
| 22 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.4 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 4.01038E-04 | -8.36025E-06 | -4.92569E-07 |
| 9 | 0 | 2.35077E-04 | -1.57539E-05 | 0 |
| 13 | 0 | -4.86266E-04 | 5.75719E-06 | -1.27642E-06 |
| 14 | 0 | 4.56002E-04 | 1.2963E-06 | -1.18507E-06 |
| 20 | 0 | -2.91616E-04 | 0 | 0 |
| 21 | 0 | 1.80978E-04 | -3.29481E-09 | -1.02926E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.41 | mm | 0.0176 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 20.82 | mm | 0.0833 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 101.7 | mm | 0.407 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
