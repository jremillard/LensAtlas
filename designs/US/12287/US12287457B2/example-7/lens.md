# Camera lens, 17 elements, 32.015 mm, f/1.03

- lens: US12287457B2/example-7
- source: US12287457B2
- example: Example 7, TABLE-US-00023 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32.015
- f_number: 1.03
- half_field_deg: 25.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
17 elements and 2 aspheric surfaces. The focal length is 32.015 mm at f/1.03, with a half field of
25.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.7062 | 2 | 1.481 / 58.56 | element 1 |
| 2 | 31.10811 | 16.659 | air |  |
| 3 | -41.62266 | 1.85 | 1.48381 / 58.04 | element 2 |
| 4 | -180.22621 | 0.433 | air |  |
| 5 | 577.01458 | 4.667 | 1.99827 / 17.5 | element 3 |
| 6 | -128.95645 | 2.98 | air |  |
| 7 | -60.32679 | 1.6 | 1.59799 / 38.2 | element 4 |
| 8 | 120.77856 | 0.293 | air |  |
| 9 | 96.79214 | 16.506 | 1.59282 / 68.62 | element 5 |
| 10 | -34.5176 | 2 | 1.96322 / 27.49 | element 6 |
| 11 | -55.32247 | 0.1 | air |  |
| 12 | 548.34765 | 4 | 2.00069 / 25.46 | element 7 |
| 13 | -260.44696 | 0.1 | air |  |
| 14 | 114.07574 | 8.107 | 1.5931 / 61.42 | element 8 |
| 15 | -125.02189 | 0.1 | air |  |
| 16 | 45.39753 | 5.907 | 1.61698 / 60.5 | element 9 |
| 17 | 97.76183 | 0.36 | air |  |
| 18 | 35.30164 | 8.671 | 1.86596 / 41.4 | element 10 |
| 19 | 451.4364 | 1.01 | 1.75562 / 27.22 | element 11 |
| 20 | 36.94392 | 1.85 | air |  |
| 21 | 61.14358 | 1.3 | 1.77421 / 26.29 | element 12 |
| 22 | 21.24536 | 9.368 | air |  |
| 23 | infinity | 10.658 | air | stop |
| 24 | -22.22605 | 1.21 | 1.87078 / 21.46 | element 13 |
| 25 | -110.31722 | 3.5 | 1.9439 / 26.98 | element 14 |
| 26 | -31.87002 | 0.1 | air |  |
| 27 | 35.62614 | 7.192 | 1.91949 / 36.05 | element 15 |
| 28 | -42.5613 | 1.21 | 1.69463 / 30.38 | element 16 |
| 29 | 31.56263 | 2 | air |  |
| 30 | 60.21733 | 4.592 | 1.8061 / 40.73 | element 17, asphere |
| 31 | -69.19818 | 11.01 | air | asphere |
| 32 | infinity | 2.15 | 1.54763 / 54.98 |  |
| 33 | infinity | 1.31 | air |  |
| 34 | infinity | 0.7 | 1.49784 / 54.98 |  |
| 35 | infinity | 1.114 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 30 | 0 | -3.8832363E-06 | -1.3837629E-07 | 4.5016314E-09 | -8.2103198E-11 | 8.5623613E-13 | -5.2452031E-15 | 1.8371138E-17 |
| 31 | 0 | 5.1039857E-06 | -1.2077911E-07 | 3.7710259E-09 | -6.7507922E-11 | 6.8923185E-13 | -4.021523E-15 | 1.2813265E-17 |

| surface | A18 | A20 |
|---|---|---|
| 30 | -3.2833677E-20 | 2.1581715E-23 |
| 31 | -1.8796185E-20 | 6.7070565E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.015 | mm | 0.128 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
