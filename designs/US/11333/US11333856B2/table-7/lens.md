# Miniature camera lens, 6 elements, 1.29303 mm

- lens: US11333856B2/table-7
- source: US11333856B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.29303
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD. from the patent "Optical lens
assembly and imaging device". It has 6 elements and 7 aspheric surfaces. The focal length is 1.29303
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.0000 | 0.95 | 1.77 / 49.61 | element 1 |
| 2 | 3.5000 | 1.9532 | air |  |
| 3 | 9.6970 | 0.9246 | 1.51 / 56.29 | element 2, asphere |
| 4 | 1.3963 | 1.4346 | air | asphere |
| 5 | -30.0000 | 2.6274 | 1.85 / 23.79 | element 3 |
| 6 | -3.9566 | 0.691 | air |  |
| 7 | infinity | 0.3 | air | stop |
| 8 | 4.4966 | 2.153 | 1.51 / 60.00 | element 4, asphere |
| 9 | -0.9000 | 0.6 | 1.64 / 23.53 | element 5, asphere |
| 10 | -31.4259 | 0.2195 | air | asphere |
| 11 | 3.6148 | 1.3829 | 1.53 / 56.07 | element 6, asphere |
| 12 | -3.1962 | 0.0999 | air | asphere |
| 13 | infinity | 0.55 | 1.52 / 64.21 | filter or cover glass |
| 14 | infinity | 0.4494 | air |  |
| 15 | infinity | 0.4 | 1.52 / 64.21 | filter or cover glass |
| 16 | infinity | 1.5142 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -150 | 4.1028E-04 | -4.4139E-04 | 3.5402E-05 | -1.1267E-06 | 1.2826E-08 |
| 4 | -1.2 | 7.7724E-03 | 3.1758E-03 | 1.2543E-03 | -2.621E-04 | 5.283E-04 |
| 8 | -5.5874 | 1.0757E-02 | -3.9354E-03 | 6.9493E-03 | -1.0753E-02 | 4.9358E-03 |
| 9 | -2.7545 | -1.9753E-02 | 6.3093E-02 | -5.7279E-02 | 3.1369E-02 | -1.1042E-02 |
| 10 | 367.1095 | 2.1598E-03 | 3.6372E-03 | 7.8116E-04 | -2.2797E-04 | -6.5804E-05 |
| 11 | -20.1867 | 2.2618E-03 | 2.566E-04 | -6.5855E-05 | 4.5729E-05 | -4.4022E-05 |
| 12 | -3.3288 | 8.1143E-03 | 1.374E-04 | 7.7529E-04 | -9.575E-05 | 4.5598E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.29303 | mm | 0.0118 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.21, 1.535 for 1.53 / 56.07
  the focal length is 1.293 mm and the rays meet; with the printed ones it is 1.304 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
