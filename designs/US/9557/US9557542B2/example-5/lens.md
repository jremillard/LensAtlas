# Zoom lens, 12 elements, 14.86 to 102.47 mm, f/4.35 to 6.42

- lens: US9557542B2/example-5
- source: US9557542B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 14.86 to 102.47
- f_number: 4.35 to 6.42
- half_field_deg: 41.53 to 5.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 12 elements and 6 aspheric surfaces. The focal length is 14.86 to 102.47 mm at f/4.35
to 6.42, with a half field of 41.53 to 5.99 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 14.86 | 4.35 | 41.531 | 0.5 | 23.34 | 2 | 24.36 |
| 2 | 23.78 | 4.45 | 25.607 | 2.97 | 13.66 | 5.99 | 25.43 |
| 3 | 38.65 | 4.97 | 15.7265 | 9.34 | 7.21 | 12.59 | 20.89 |
| 4 | 62.43 | 5.03 | 9.768 | 17.05 | 2.97 | 16.57 | 16.89 |
| 5 | 102.47 | 6.42 | 5.9935 | 22.49 | 0.5 | 9.58 | 27.94 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64 | 1.2 | 2.00069 / 25.46 | element 1 |
| 2 | 33.967 | 0.19 | air |  |
| 3 | 34.396 | 4.39 | 1.72916 / 54.68 | element 2 |
| 4 | 184.892 | 0.1 | air |  |
| 5 | 29.656 | 4.02 | 1.72916 / 54.68 | element 3 |
| 6 | 101.538 | d6 | air |  |
| 7 | 88.013 | 0.9 | 2.0033 / 28.27 | element 4 |
| 8 | 10.85 | 5.56 | air |  |
| 9 | -29.27 | 0.8 | 1.85135 / 40.1 | element 5, asphere |
| 10 | 93.479 | 0.28 | air | asphere |
| 11 | 29.867 | 3.43 | 1.94595 / 17.98 | element 6 |
| 12 | -32.003 | 0.93 | air |  |
| 13 | -20.444 | 0.8 | 1.883 / 40.76 | element 7 |
| 14 | -99.281 | d14 | air |  |
| 15 | 12.424 | 3.21 | 1.58313 / 59.38 | element 8, asphere |
| 16 | -38.68 | 1.5 | air | asphere |
| 17 | infinity | 1.5 | air | stop |
| 18 | 100 | 0.8 | 1.91082 / 35.25 | element 9 |
| 19 | 9.831 | 3.59 | 1.497 / 81.61 | element 10 |
| 20 | -14.656 | d20 | air |  |
| 21 | 244.294 | 0.8 | 1.497 / 81.61 | element 11 |
| 22 | 27.928 | 0.82 | air |  |
| 23 | 315.775 | 1 | 1.52542 / 55.78 | element 12, asphere |
| 24 | 58.363 | d24 | air | asphere |
| 25 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -6.93233E-06 | -1.39005E-07 | -1.58443E-08 | 1.48511E-10 |
| 10 | 0 | -1.49162E-05 | -6.20458E-08 | -1.48805E-08 | 1.48656E-10 |
| 15 | -0.097 | -3.223E-05 | 2.95457E-07 | 1.77794E-09 | 0 |
| 16 | 0 | 9.64024E-05 | 2.74474E-07 | 0 | 0 |
| 23 | 0 | -2.57353E-05 | -9.08914E-09 | 3.24006E-09 | 0 |
| 24 | 0 | -2E-05 | -4E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.86 | mm | 0.0594 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.531 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 23.78 | mm | 0.0951 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 38.65 | mm | 0.155 | printed | TABLE-US-00005 or the text next to it |
| f_4 | focal length | position 4 | 62.43 | mm | 0.25 | printed | TABLE-US-00005 or the text next to it |
| f_5 | focal length | position 5 | 102.47 | mm | 0.41 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- The angle of view at the fourth position is printed as 9.536 degrees and is read as 19.536, which
  agrees with the printed image height 11.15.
