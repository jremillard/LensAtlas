# Camera lens, 6 elements, 17 mm

- lens: US12754395B2/table-5
- source: US12754395B2
- example: Table 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 6 elements and 10 aspheric surfaces. The focal length is 17 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.5371 | 1.1532 | 1.535 / 55.7 | element 1, asphere |
| 2 | 9.5091 | 0.5 | air | asphere |
| 3 | 8.5486 | 0.5 | 1.535 / 55.7 | element 2, asphere |
| 4 | 6.8843 | 0.9298 | air | asphere |
| 5 | 8.3255 | 1.0764 | 1.535 / 55.7 | element 3, asphere |
| 6 | -4.8617 | 0.2 | air | asphere |
| 7 | -5.0284 | 2 | 1.847 / 23.8 | element 4 |
| 8 | -11.6864 | 0.6313 | air |  |
| 9 | -5.8853 | 1 | 1.661 / 20.4 | element 5, asphere |
| 10 | -5.1216 | 0.9362 | air | asphere |
| 11 | -5.3356 | 1 | 1.535 / 55.7 | element 6, asphere |
| 12 | 7.7336 | 4.3722 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 | filter or cover glass |
| 14 | infinity | 1.0906 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.77837 | -7.41054E-04 | -1.38728E-04 | -1.5E-05 | -2E-06 | -1.20325E-07 | -7.04244E-09 | -4.68407E-11 | 1.14739E-11 | -1.35278E-11 |
| 2 | -7.42316 | -1.43943E-04 | -7.6E-05 | -1.1E-05 | -1E-06 | -1.01525E-07 | -1.86514E-08 | -2.4362E-09 | -1.01266E-11 | 4.16332E-11 |
| 3 | 1.95804 | 2.03459E-04 | 1.51322E-04 | 1.3E-05 | 2.77363E-07 | -9.87924E-08 | -1.44763E-08 | -1.54399E-09 | -2.4643E-10 | -6.49894E-11 |
| 4 | -2.10761 | -5.40313E-04 | -1.96347E-04 | -2.3E-05 | -1E-06 | -1.06934E-07 | 2.13027E-10 | 9.59884E-10 | 8.65875E-11 | -9.86239E-11 |
| 5 | 0.132898 | -4.90757E-04 | 4E-05 | 1E-05 | 1E-06 | 8.694E-08 | -4.38301E-09 | 1.18336E-10 | 2.16965E-10 | 3.67232E-10 |
| 6 | -2.04301 | 7.89561E-04 | 2.70949E-04 | 4.4E-05 | 3E-06 | -2.74872E-08 | 2.22966E-08 | 6.03234E-09 | 2.24336E-09 | 5.25135E-10 |
| 9 | -19.6111 | 3.87679E-03 | 5.8E-05 | -3.7E-05 | -4E-06 | 3.24882E-07 | 3.55549E-07 | 7.6603E-08 | 7.14866E-09 | -2.67024E-09 |
| 10 | -12.7127 | 3.03797E-03 | -7.51293E-04 | -9.6E-05 | 1.6E-05 | 4E-06 | 1.36732E-07 | -6.58587E-08 | -5.51034E-09 | 7.18658E-09 |
| 11 | 4.41264 | -1.61124E-02 | -8.77713E-04 | 3.04283E-04 | 1.8E-05 | 4E-06 | 2E-06 | 3.41403E-07 | 7.12623E-09 | -1.91112E-08 |
| 12 | -15.0746 | -1.86544E-02 | 2.53006E-03 | -1.55907E-04 | -2.74488E-06 | 1.96635E-06 | 2.18286E-07 | 4.53269E-09 | -2.28886E-09 | -7.06925E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17 | mm | 0.068 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
