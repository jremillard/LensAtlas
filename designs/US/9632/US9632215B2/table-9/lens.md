# Camera lens, 6 elements, 4.4 mm, f/1.8

- lens: US9632215B2/table-9
- source: US9632215B2
- example: Table 9, in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.4
- f_number: 1.8
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Lens module". It has 6
elements with 12 aspheric surfaces. The focal length is 4.4 mm at f/1.8, with a half field of 35
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.8637138 | 0.23 | 1.5441 / 56.092784 | element 1, asphere |
| 2 | 2.877446 | 0.1694916 | air | asphere |
| 3 | 2.215542 | 0.7797962 | 1.5441 / 56.092784 | element 2, asphere |
| 4 | -5.170679 | 0.06 | air | asphere |
| 5 | 67.433425 | 0.4654258 | 1.632 / 23.407407 | element 3, asphere |
| 6 | 3.184439 | 0.5111926 | air | asphere |
| 7 | -3.740586 | 0.302775 | 1.5441 / 56.092784 | element 4, asphere |
| 8 | -3.562462 | 0.06 | air | asphere |
| 9 | 1197.4801 | 1.4681611 | 1.5441 / 56.092784 | element 5, asphere |
| 10 | -1.76099 | 0.1504279 | air | asphere |
| 11 | 4.5897101 | 0.4257628 | 1.5441 / 56.092784 | element 6, asphere |
| 12 | 1.0176819 | 0.3859835 | air | asphere |
| 13 | infinity | 0.21 | 1.516798 / 64.1983 | filter |
| 14 | infinity | 0.5992088 | air |  |
| 15 | infinity | 0.0007647 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.103261 | -5.5873E-02 | -4.575E-03 | 0 | 0 | 0 | 0 | 0 |
| 2 | -1.581197 | -7.6873E-02 | 6.8724E-03 | 0 | 0 | 0 | 0 | 0 |
| 3 | -2.005219055 | 8.428997E-03 | 8.076355E-03 | -1.555702E-03 | -7.84321E-04 | 0 | 0 | 0 |
| 4 | 1.1174162 | -7.46E-04 | -2.0457E-02 | 1.37992E-02 | -2.94E-03 | 0 | 0 | 0 |
| 5 | 3.8991602 | -4.4985E-02 | -1.2649E-02 | 1.85321E-02 | 4.963E-04 | -1.707E-03 | 0 | 0 |
| 6 | -4.653247 | -2.057E-02 | 3.6941E-03 | 3.1247E-03 | 2.5303E-03 | 1.2599E-03 | 0 | 0 |
| 7 | 3.7945214 | -1.9625E-02 | -3.0528E-02 | 5.06201E-02 | -2.4504E-02 | 8.6137E-03 | 0 | 0 |
| 8 | -13.43453 | 7.927E-03 | -2.19395E-01 | 3.553648E-01 | -2.91551E-01 | 1.558382E-01 | -5.1224E-02 | 7.8261E-03 |
| 9 | -3 | 7.491303E-02 | -2.2439908E-01 | 2.9035207E-01 | -2.1758726E-01 | 9.828589E-02 | -2.507027E-02 | 2.67779E-03 |
| 10 | -0.416597 | 1.919086E-01 | -2.32184E-01 | 2.009583E-01 | -1.22647E-01 | 5.26059E-02 | -1.4356E-02 | 2.2741E-03 |
| 11 | -1 | -1.73202E-01 | -2.696E-03 | 2.45903E-02 | -5.765E-03 | 3.96E-04 | 0 | 0 |
| 12 | -3.820054 | -1.24615E-01 | 6.35906E-02 | -2.5596E-02 | 7.44E-03 | -1.41E-03 | 1.53E-04 | -6.4E-06 |

| surface | A18 |
|---|---|
| 10 | -1.84E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4 | mm | 0.051 | printed | lens table of Table 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The first column of the table of aspheric terms (Table 10) is printed one line too low: its first
  number, 2.8637138, repeats the radius of surface 1. The numbers after it are taken as K, A4 and
  A6; with them the lens is sharp on the axis within 1.2 um per mm of focal length, and with the
  printed lines it is not.
- The empty cells of A12 in Table 10 are not marked. The three numbers of the first block belong to
  surfaces 5, 6 and 7: only this choice is sharp.
