# Camera lens, 22 elements, 72.042 mm, f/2.91

- lens: US12800891B2/table-13
- source: US12800891B2
- example: Table 13, TABLE-US-00013 in text.md
- type: camera lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 72.042
- f_number: 2.91
- half_field_deg: 16.41
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by TAMRON CO., LTD. from the patent "Zoom lens and imaging apparatus". It has 22
elements and 3 aspheric surfaces. The focal length is 72.042 mm at f/2.91, with a half field of
16.41 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.4071 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 156.799 | 1.5 | 1.8061 / 33.27 | element 1 |
| 2 | 82.1936 | 8.5 | 1.437 / 95.1 | element 2 |
| 3 | -386.1731 | 0.2 | air |  |
| 4 | 65.5052 | 7.3925 | 1.497 / 81.61 | element 3 |
| 5 | 325.2379 | 1 | air |  |
| 6 | 118.805 | 3.3068 | 1.8061 / 33.27 | element 4 |
| 7 | -238.8145 | 0.2 | air |  |
| 8 | 4543.2994 | 1.1 | 1.7725 / 49.6 | element 5 |
| 9 | 32.8014 | 5.5832 | air |  |
| 10 | -75.1944 | 1 | 1.618 / 63.39 | element 6 |
| 11 | 167.3735 | 0.2 | air |  |
| 12 | 58.7908 | 3.8917 | 1.84666 / 23.78 | element 7 |
| 13 | -359.8571 | 7.1477 | air |  |
| 14 | -38.3817 | 0.9 | 1.8707 / 40.73 | element 8 |
| 15 | -276.3938 | 19.8051 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 73.677 | 3.6741 | 1.77377 / 47.17 | element 9 |
| 18 | -265.4944 | 0.2 | air | asphere |
| 19 | 113.7271 | 4.1828 | 1.72916 / 54.67 | element 10 |
| 20 | -89.9583 | 0.2 | air |  |
| 21 | 63.4557 | 4.6037 | 1.497 / 81.61 | element 11 |
| 22 | -96.5853 | 1 | 1.92119 / 23.96 | element 12 |
| 23 | 92.4759 | 2.7 | air |  |
| 24 | -452.444 | 0.9 | 1.73037 / 32.23 | element 13 |
| 25 | 24.372 | 4.8384 | 1.80518 / 25.46 | element 14 |
| 26 | 72.9872 | 12.9935 | air |  |
| 27 | 198.0883 | 3.2572 | 1.91082 / 35.25 | element 15 |
| 28 | -72.2124 | 0.2 | air |  |
| 29 | 59.0048 | 5.1309 | 1.59282 / 68.62 | element 16 |
| 30 | -41.111 | 1 | 1.90366 / 31.31 | element 17 |
| 31 | 2451.2836 | 8.6903 | air |  |
| 32 | 98.9713 | 2.4397 | 1.92286 / 20.88 | element 18 |
| 33 | -368.085 | 0.8 | 1.91082 / 35.25 | element 19 |
| 34 | 33.6233 | 11.3837 | air |  |
| 35 | 47.9002 | 6.8564 | 1.62004 / 36.3 | element 20 |
| 36 | -55.7782 | 0.5432 | air |  |
| 37 | 5000 | 1.6 | 1.51633 / 64.06 | element 21, asphere |
| 38 | 44.7227 | 8.1603 | air | asphere |
| 39 | -22.9749 | 1.3 | 1.8707 / 40.73 | element 22 |
| 40 | -38.7218 | 19.1188 | air |  |
| 41 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 42 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | 2.05238E-06 | 2.45175E-11 | 1.35807E-13 | -7.1421E-17 |
| 37 | 0 | 3.38115E-06 | 2.09052E-09 | 4.56355E-11 | 3.4779E-14 |
| 38 | 0 | 1.42791E-07 | 2.50957E-09 | -7.80453E-13 | 1.96116E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72.0418 | mm | 0.288 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 16.4071 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
