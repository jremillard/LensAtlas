# Zoom lens, 12 elements, 6.05 to 29.96 mm, f/3.59 to 5.9

- lens: US8018659B2/example-1
- source: US8018659B2
- example: Numerical Example 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.05 to 29.96
- f_number: 3.59 to 5.9
- half_field_deg: 38.6 to 7.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 12 elements and 6 aspheric surfaces. The focal
length is 6.05 to 29.96 mm at f/3.59 to 5.9, with a half field of 38.6 to 7.2 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d14 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.04963 | 3.5859 | 38.6 | 0.60022 | 8.8682 | 6.80942 | 4.27905 | 5.04621 |
| 2 | 13.53497 | 3.8812 | 15.7 | 5.80542 | 3.66202 | 5.86043 | 4.49257 | 5.78484 |
| 3 | 29.95969 | 5.9 | 7.2 | 8.07375 | 1.39477 | 1.19818 | 12.93804 | 1.99849 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 2.14352 / 17.77 | element 1 |
| 2 | 17.7707 | 1.7 | air |  |
| 3 | infinity | 9.8 | 2.14352 / 17.77 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 36.7977 | 1.8 | 1.7432 / 49.34 | element 2, asphere |
| 6 | -26.1139 | 0.15 | air |  |
| 7 | 18.0524 | 1.8 | 1.8061 / 40.92 | element 3 |
| 8 | -225.8693 | d8 | air |  |
| 9 | -26.0381 | 0.5 | 1.83481 / 42.71 | element 4 |
| 10 | 12.3297 | 1.1 | air | asphere |
| 11 | -15.8199 | 0.5 | 1.8061 / 40.92 | element 5 |
| 12 | 9.1954 | 1.5 | 1.94595 / 17.98 | element 6 |
| 13 | 175.498 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 6.2983 | 2.5 | 1.83481 / 42.71 | element 7, asphere |
| 16 | -20.9769 | 0.15 | air | asphere |
| 17 | 11.8057 | 1.6 | 1.6968 / 55.53 | element 8 |
| 18 | -25.4996 | 0.5 | 2.00069 / 25.46 | element 9 |
| 19 | 4.4488 | d19 | air |  |
| 20 | 13.7404 | 1.6 | 1.5254 / 56.25 | element 10, asphere |
| 21 | -285.2486 | d21 | air |  |
| 22 | -36.6327 | 0.6 | 2.14352 / 17.77 | element 11, asphere |
| 23 | 42.8739 | 2 | 1.51633 / 64.14 | element 12 |
| 24 | -9.1931 | 0.6 | air |  |
| 25 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.9996 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -0.3283 | -4.4E-06 | 6.0678E-08 | -8.9615E-10 |
| 10 | -0.8898 | -9.6527E-06 | 5.433E-06 | -8.3037E-08 |
| 15 | -0.5934 | -5.4855E-05 | 4.0626E-06 | 3.1128E-07 |
| 16 | -0.7623 | 4.8992E-04 | -2.6005E-06 | 4.3095E-07 |
| 20 | -0.7181 | 2.4448E-04 | -9.1778E-06 | -3.281E-07 |
| 22 | 3.5846 | -3.4288E-04 | 1.1625E-05 | 1.7829E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.04963 | mm | 0.0242 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.99957 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.6 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 13.53497 | mm | 0.0541 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.99957 | mm | 0.00677 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.7 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 29.95969 | mm | 0.12 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.99957 | mm | 0.015 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.2 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
