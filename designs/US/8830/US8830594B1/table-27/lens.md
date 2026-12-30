# Miniature camera lens, 6 elements, 3.02 mm, f/2.15

- lens: US8830594B1/table-27
- source: US8830594B1
- example: Table 19, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.02
- f_number: 2.15
- half_field_deg: 44.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.02 mm at f/2.15, with a half field of
44.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.15 (focal length divided by entrance pupil diameter).
- Half field: 44.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.104 | air | stop |
| 2 | 2.032 | 0.386 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.846 | 0.134 | air | asphere |
| 4 | 1.875 | 0.24 | 1.640 / 23.3 | element 2, asphere |
| 5 | 1.834 | 0.234 | air | asphere |
| 6 | 16.285 | 0.552 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.261 | 0.245 | air | asphere |
| 8 | -0.700 | 0.29 | 1.640 / 23.3 | element 4, asphere |
| 9 | -1.317 | 0.025 | air | asphere |
| 10 | 2.758 | 0.543 | 1.544 / 55.9 | element 5, asphere |
| 11 | -3.791 | 0.047 | air | asphere |
| 12 | 1.208 | 0.494 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.848 | 0.65 | air | asphere |
| 14 | infinity | 0.175 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.486 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.77372 | -1.771E-02 | -1.0778E-01 | 6.3436E-01 | -2.0914E+00 | 3.1494E+00 | -2.0293E+00 | 0 |
| 3 | -6.7202 | -2.0911E-01 | 9.1587E-02 | 4.2868E-02 | -5.9932E-01 | 4.1686E-01 | -1.9151E-01 | 0 |
| 4 | -1.7943 | -3.1723E-01 | -1.6399E-01 | 9.642E-01 | -3.2985E+00 | 5.0837E+00 | -3.5278E+00 | 0 |
| 5 | -4.4472 | -1.0267E-01 | -2.1264E-01 | 5.0269E-01 | -7.5207E-01 | 6.4664E-01 | -3.8591E-01 | 0 |
| 6 | -49.948 | -8.7327E-02 | 2.963E-01 | -9.281E-01 | 1.371E+00 | -1.0317E+00 | 2.3191E-01 | 0 |
| 7 | -1.5694 | -1.9293E-01 | 1.5406E-01 | 9.5388E-02 | -3.7655E-01 | 2.2853E-01 | -1.6526E-02 | 0 |
| 8 | -1.3634 | 7.0197E-03 | 2.9175E-01 | -4.7602E-02 | -3.9422E-01 | 4.5394E-01 | -1.5552E-01 | 0 |
| 9 | -1.3716 | -1.5602E-01 | 4.6782E-01 | -5.5502E-01 | 4.3054E-01 | -1.6885E-01 | 2.4655E-02 | 0 |
| 10 | -20.027 | 7.4738E-02 | -5.1211E-02 | 7.0663E-03 | -9.5526E-05 | 0 | 0 | 0 |
| 11 | -0.27487 | 2.1626E-01 | -1.1348E-01 | 2.4288E-02 | -1.9282E-03 | 0 | 0 | 0 |
| 12 | -4.5366 | -2.0343E-01 | 9.7069E-02 | -4.6786E-02 | 1.91E-02 | -4.5274E-03 | 5.4419E-04 | -2.6084E-05 |
| 13 | -3.2079 | -1.5405E-01 | 8.1502E-02 | -3.4258E-02 | 9.7031E-03 | -1.7024E-03 | 1.6589E-04 | -6.8273E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.02 | mm | 0.0121 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
