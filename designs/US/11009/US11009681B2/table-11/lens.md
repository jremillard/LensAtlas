# Miniature camera lens, 6 elements, 3.92 mm, f/2.4

- lens: US11009681B2/table-11
- source: US11009681B2
- example: Table 11, TABLE-US-00011 in text.md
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
| 1 | 13.511 | 0.726 | 1.56 / 75.1 | element 1 |
| 2 | 5.233 | 2.257 | air |  |
| 3 | 9.176 | 4.701 | 1.65 / 21.5 | element 2, asphere |
| 4 | 2.698 | 0.996 | air | asphere |
| 5 | 5.523 | 2.632 | 1.68 / 32.7 | element 3, asphere |
| 6 | -5.788 | 0.095 | air | asphere |
| 7 | infinity | 0.035 | air |  |
| 8 | 4.108 | 1.463 | 1.54 / 56.1 | element 4, asphere |
| 9 | -3.456 | 0.2 | air | asphere |
| 10 | -4.337 | 1.509 | 1.65 / 21.5 | element 5, asphere |
| 11 | 19.968 | 1.028 | air | asphere |
| 12 | 6.545 | 0.857 | 1.54 / 56.1 | element 6, asphere |
| 13 | 3.319 | 0.681 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 1.17 | -8.06E-04 | -5.53E-05 | -1.82E-06 | 6.86E-08 | 0 |
| 4 | -0.03 | 2.16E-03 | -1.39E-03 | 9.6E-06 | -5.63E-05 | 0 |
| 5 | -0.77 | 7.99E-04 | -7.7E-04 | -5.14E-05 | -2.74E-05 | 0 |
| 6 | -4.92 | -1.1E-03 | 3.18E-04 | -4.66E-04 | 2.84E-04 | 0 |
| 8 | 2.97 | -7.51E-03 | -1.28E-03 | -1.39E-03 | 3.15E-04 | 0 |
| 9 | 0.74 | -3.54E-02 | 2.17E-02 | -8.33E-03 | 1.45E-03 | 0 |
| 10 | 4.66 | -2.47E-02 | 2.49E-02 | -9.74E-03 | 2.18E-03 | -5.2E-05 |
| 11 | 41.15 | 1.7E-03 | 7.07E-03 | -2.03E-03 | 2.89E-04 | -1.16E-05 |
| 12 | -49.45 | -2.65E-02 | 2.12E-05 | 6.28E-04 | -7.78E-05 | -5E-06 |
| 13 | -2.7 | -3.2E-02 | 5.03E-03 | -6.56E-04 | 5.29E-05 | -2.31E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.92 | mm | 0.0681 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 56.1
  the focal length is 3.923 mm and the rays meet; with the printed ones it is 3.856 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
