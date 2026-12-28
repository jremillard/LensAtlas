# Zoom lens, 18 elements, 9.06 to 353.84 mm, f/2.88 to 6.49

- lens: US10895714B2/table-2
- source: US10895714B2
- example: Table 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.06 to 353.84
- f_number: 2.88 to 6.49
- half_field_deg: 35.52 to 1.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Optical system and optical apparatus
including the same". It has 18 elements and 6 aspheric surfaces. The focal length is 9.06 to 353.84
mm at f/2.88 to 6.49, with a half field of 35.52 to 1.28 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d14 | d15 | d24 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.06 | 2.88 | 35.52 | 1 | 43.36 | 4.91 | 4.33 | 8.4 | 3.99 |
| 2 | 43.42 | 5 | 10 | 45.7 | 10.5 | 15.1 | 3.93 | 5.41 | 23.84 |
| 3 | 353.84 | 6.49 | 1.28 | 84.66 | 0.68 | 0.29 | 1.49 | 28.38 | 19.78 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 277.034 | 1.95 | 1.83481 / 42.73 | element 1 |
| 2 | 78.236 | 6.47 | 1.497 / 81.54 | element 2 |
| 3 | -579.585 | 0.1 | air |  |
| 4 | 76.297 | 5.41 | 1.43387 / 95.1 | element 3 |
| 5 | 702.461 | 0.1 | air |  |
| 6 | 79.014 | 3.83 | 1.497 / 81.54 | element 4 |
| 7 | 221.639 | d7 | air |  |
| 8 | 50.139 | 1 | 1.72903 / 54.04 | element 5, asphere |
| 9 | 11.259 | 8.95 | air | asphere |
| 10 | -17.165 | 0.7 | 1.59282 / 68.63 | element 6 |
| 11 | 290.855 | 0.1 | air |  |
| 12 | 35.241 | 5.96 | 1.75211 / 25.05 | element 7 |
| 13 | -12.993 | 0.6 | 2.001 / 29.13 | element 8 |
| 14 | -60.588 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 15.888 | 2.97 | 1.497 / 81.61 | element 9, asphere |
| 17 | -111.082 | 4.65 | air | asphere |
| 18 | 43.674 | 1.66 | 1.497 / 81.54 | element 10 |
| 19 | -115.426 | 4.17 | air |  |
| 20 | 112.858 | 0.45 | 1.95375 / 32.32 | element 11 |
| 21 | 11.025 | 2.66 | 1.48749 / 70.23 | element 12 |
| 22 | 476.148 | 2.6 | air |  |
| 23 | 29.949 | 1.52 | 1.62004 / 36.26 | element 13 |
| 24 | -72.38 | d24 | air |  |
| 25 | 49.927 | 1.24 | 1.67542 / 34.82 | element 14 |
| 26 | -59.622 | 0.6 | 1.7725 / 49.6 | element 15 |
| 27 | 28.517 | d27 | air | asphere |
| 28 | 18.841 | 0.5 | 1.91082 / 35.25 | element 16 |
| 29 | 9.245 | 5.82 | 1.67542 / 34.82 | element 17 |
| 30 | -11.373 | 0.7 | 1.85135 / 40.1 | element 18 |
| 31 | 30.744 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 2.47795E-05 | -1.74662E-07 | 9.26391E-10 | -1.13242E-12 |
| 9 | 0 | 1.96953E-06 | -2.74501E-07 | 0 | 0 |
| 16 | 0 | -2.26841E-05 | -7.30345E-08 | -2.65549E-10 | -2.22745E-13 |
| 17 | 0 | 1.73755E-05 | -5.51244E-08 | 0 | 0 |
| 27 | 0 | -3.65728E-06 | 2.45181E-07 | -9.54069E-09 | 1.12175E-10 |
| 31 | 0 | -4.82489E-05 | -6.71531E-07 | 1.04746E-08 | -1.18274E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.06 | mm | 0.0362 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.99 | mm | 0.016 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 43.42 | mm | 0.174 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.84 | mm | 0.0954 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 353.84 | mm | 1.42 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 19.78 | mm | 0.177 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
