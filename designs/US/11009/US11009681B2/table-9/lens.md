# Miniature camera lens, 6 elements, 3.92 mm, f/2.4

- lens: US11009681B2/table-9
- source: US11009681B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.92
- f_number: 2.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sintai Optical (Shenzhen) Co., Ltd. from the patent "Photographing lens".
It has 6 elements and 10 aspheric surfaces. The focal length is 3.92 mm at f/2.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.758.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.463 | 0.804 | 1.59 / 67 | element 1 |
| 2 | 5.018 | 2.652 | air |  |
| 3 | 7.602 | 3.909 | 1.65 / 21.5 | element 2, asphere |
| 4 | 2.356 | 1.117 | air | asphere |
| 5 | 4.813 | 2.976 | 1.68 / 31.6 | element 3, asphere |
| 6 | -6.538 | 0.238 | air | asphere |
| 7 | infinity | -0.108 | air |  |
| 8 | 3.968 | 1.527 | 1.54 / 56.1 | element 4, asphere |
| 9 | -3.592 | 0.199 | air | asphere |
| 10 | -4.970 | 0.99 | 1.66 / 20.4 | element 5, asphere |
| 11 | 12.771 | 1.048 | air | asphere |
| 12 | 7.762 | 1.148 | 1.54 / 56.1 | element 6, asphere |
| 13 | 3.913 | 0.982 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.43 | -1.34E-03 | -8.44E-05 | 1.01E-06 | 4.07E-08 | 0 |
| 4 | -0.46 | -4.45E-03 | -1.11E-03 | -1.72E-06 | -3.87E-06 | 0 |
| 5 | -2.71 | -1.4E-04 | -4.17E-04 | -9.7E-05 | 1.78E-05 | 0 |
| 6 | -1.93 | -1.99E-03 | 2.45E-03 | -7.95E-04 | 2.49E-04 | 0 |
| 8 | 2.75 | -1.12E-02 | 1.2E-03 | -9.81E-04 | 3.75E-05 | 0 |
| 9 | 1.12 | -2.74E-02 | 1.87E-02 | -7.56E-03 | 1.29E-03 | 0 |
| 10 | 2.83 | -1.86E-02 | 2.18E-02 | -1.06E-02 | 1.81E-03 | 3.99E-05 |
| 11 | 41.65 | 5.64E-03 | 7.8E-03 | -3.21E-03 | 4.24E-04 | -1.01E-05 |
| 12 | -75.79 | -1.6E-02 | -8.34E-04 | 6.93E-04 | -1.1E-04 | 2.92E-07 |
| 13 | -0.73 | -2.91E-02 | 4.01E-03 | -5.24E-04 | 4.19E-05 | -1.79E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.92 | mm | 0.0187 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.661 for 1.66 / 20.4
  the focal length is 3.908 mm and the rays meet; with the printed ones it is 3.903 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
