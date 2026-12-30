# Miniature camera lens, 7 elements, 3.975 mm, f/2.05

- lens: US10359605B2/table-5
- source: US10359605B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.975
- f_number: 2.05
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.975 mm at f/2.05.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.076 behind surface 1, as printed in the patent.
- F-number 2.05 (focal length divided by entrance pupil diameter).
- Field: image heights up to 2.994.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.239 | 0.18 | 1.6713 / 19.24 | element 1, asphere |
| 2 | 1.535 | 0.17 | air | asphere |
| 3 | 2.728 | 0.479 | 1.5445 / 55.99 | element 2, asphere |
| 4 | 23.131 | 0.08 | air | asphere |
| 5 | 2.165 | 0.304 | 1.7500 / 26.00 | element 3, asphere |
| 6 | 3.116 | 0.618 | air | asphere |
| 7 | 9.028 | 0.405 | 1.6713 / 19.24 | element 4, asphere |
| 8 | 4.151 | 0.351 | air | asphere |
| 9 | -6.455 | 1.049 | 1.5352 / 56.12 | element 5, asphere |
| 10 | -1.152 | 0.02 | air | asphere |
| 11 | 13.035 | 0.15 | 1.5352 / 56.12 | element 6, asphere |
| 12 | 2.904 | 0.1 | air | asphere |
| 13 | 2.744 | 0.936 | 1.5352 / 56.12 | element 7, asphere |
| 14 | 1.395 | 1.154 | air | asphere |
| 15 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 16 | infinity | 0.138 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.3305 | -4.6355E-02 | 1.3899E-03 | 1.2577E-02 | -2.6526E-04 | -4.7743E-03 | 1.5659E-03 | 0 |
| 2 | -3.0717 | -3.6674E-02 | -1.3216E-02 | 1.5621E-02 | 1.3579E-02 | -2.1678E-02 | 1.4337E-02 | 0 |
| 3 | -3.9372 | -2.0755E-02 | -3.7241E-02 | -2.8718E-02 | 2.8532E-03 | 3.3185E-02 | -1.9247E-02 | 0 |
| 4 | 0 | -9.0281E-02 | -2.1677E-02 | -8.7699E-04 | 1.001E-03 | 3.1968E-03 | 2.8975E-03 | -7.9951E-03 |
| 5 | 0 | -1.0805E-02 | 1.0283E-02 | 5.7603E-03 | 3.0766E-03 | 4.8694E-03 | -1.4328E-03 | -3.9468E-04 |
| 6 | 0 | 1.5203E-02 | 5.0462E-03 | -2.4358E-03 | 9.3527E-03 | 3.2035E-03 | 1.5599E-03 | 1.5415E-03 |
| 7 | -96.323 | -1.1006E-01 | -1.8825E-02 | -2.1841E-02 | 1.1023E-02 | 9.3635E-03 | 1.8178E-03 | -1.4966E-04 |
| 8 | 7.3914 | -6.9128E-02 | -1.5284E-02 | 1.8756E-03 | 2.1671E-04 | 2.7908E-04 | 0 | 0 |
| 9 | -32.903 | 6.723E-03 | 1.5366E-02 | -9.7724E-03 | -3.6642E-04 | 7.4524E-04 | 0 | 0 |
| 10 | -2.9552 | -6.72E-02 | 1.8506E-02 | -2.1895E-03 | 7.2599E-04 | 0 | 0 | 0 |
| 11 | 21.072 | -1.5994E-02 | 2.0924E-03 | 1.4966E-04 | -2.5933E-05 | 0 | 0 | 0 |
| 12 | -3.2932 | -4.5239E-03 | -2.0999E-04 | -2.0695E-05 | 6.9612E-06 | 0 | 0 | 0 |
| 13 | -4.051 | -1.0882E-03 | -5.0197E-05 | 4.8813E-06 | -9.1151E-08 | 8.7399E-08 | 0 | 0 |
| 14 | -5.7109 | -9.4948E-03 | 1.989E-03 | -2.1251E-04 | 1.0018E-05 | 7.8287E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.975 | mm | 0.0159 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
