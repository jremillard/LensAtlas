# Zoom lens, 13 elements, 6.072 to 29.955 mm, f/3.39 to 5.9

- lens: US8018659B2/example-14
- source: US8018659B2
- example: Numerical Example 14, TABLE-US-00054 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.072 to 29.955
- f_number: 3.39 to 5.9
- half_field_deg: 37.7 to 7.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 13 elements and 6 aspheric surfaces. The focal
length is 6.072 to 29.955 mm at f/3.39 to 5.9, with a half field of 37.7 to 7.4 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d12 | d13 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.07178 | 3.3875 | 37.7 | 0.69477 | 8.26624 | 7.25378 | 2.21643 | 4.07132 |
| 2 | 13.52809 | 4.0537 | 15.5 | 5.06088 | 3.90348 | 5.35083 | 3.17585 | 5.06226 |
| 3 | 29.95461 | 5.9 | 7.4 | 7.57328 | 1.38895 | 1.19238 | 10.84933 | 1.49915 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.1748 | 10.3 | 2.14352 / 17.77 | element 1, asphere |
| 2 | infinity | 0.2 | air |  |
| 3 | 16.7286 | 2.3 | 1.8061 / 40.92 | element 2, asphere |
| 4 | -53.668 | 0.1 | 1.63494 / 23.22 | element 3, asphere |
| 5 | 3204.9577 | 0.15 | air |  |
| 6 | 14.7128 | 1.6 | 1.90366 / 31.32 | element 4 |
| 7 | 82.2131 | d7 | air |  |
| 8 | -19840 | 0.5 | 1.83481 / 42.71 | element 5 |
| 9 | 11.0784 | 1.6 | air |  |
| 10 | -9.121 | 0.5 | 1.72916 / 54.68 | element 6 |
| 11 | 13.2632 | 1.2 | 1.94595 / 17.98 | element 7 |
| 12 | 281.7281 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 5.7953 | 2.5 | 1.83481 / 42.71 | element 8, asphere |
| 15 | -18.0769 | 0.15 | air | asphere |
| 16 | 11.1053 | 1.7 | 1.6968 / 55.53 | element 9 |
| 17 | -16.671 | 0.5 | 2.00069 / 25.46 | element 10 |
| 18 | 3.7744 | d18 | air |  |
| 19 | 9.8539 | 1.6 | 1.5254 / 56.25 | element 11, asphere |
| 20 | 37.3912 | d20 | air |  |
| 21 | 16.0798 | 0.6 | 2.0033 / 28.27 | element 12 |
| 22 | 5.636 | 3 | 1.51633 / 64.14 | element 13 |
| 23 | -10.5926 | 0.6 | air |  |
| 24 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.5016 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.0366 | 2.31E-04 | -2.3544E-06 | 2.5544E-08 | -1.1763E-10 |
| 3 | -0.03 | -2.7534E-04 | 3.1374E-06 | -8.4181E-09 | 0 |
| 4 | 0.0011 | -4.5516E-04 | 9.802E-06 | -8.5631E-09 | 0 |
| 14 | -0.5838 | -1.231E-04 | -1.3763E-06 | 2.1745E-07 | 0 |
| 15 | -0.7838 | 5.7429E-04 | -1.3882E-05 | 4.2336E-07 | 0 |
| 19 | -1.0645 | 5.9099E-04 | -1.7414E-05 | 3.6786E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.07178 | mm | 0.0243 | printed | TABLE-US-00054 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.50159 | mm | 0.006 | printed | TABLE-US-00054 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.7 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00054 or the text next to it |
| f_2 | focal length | position 2 | 13.52809 | mm | 0.0541 | printed | TABLE-US-00054 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.50159 | mm | 0.00676 | printed | TABLE-US-00054 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.5 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00054 or the text next to it |
| f_3 | focal length | position 3 | 29.95461 | mm | 0.12 | printed | TABLE-US-00054 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.50159 | mm | 0.015 | printed | TABLE-US-00054 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.4 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00054 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_2` (calculated 0.471485): patent repeats one BF (the last thickness) for
  all positions; the middle-position spaces put the paraxial focus at 0.471.
