# Miniature camera lens, 6 elements, 4.285 mm, f/2.2

- lens: US10429610B2/table-9
- source: US10429610B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.285
- f_number: 2.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.285 mm at f/2.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2 behind surface 1, as printed in the patent.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.928.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.993 | 0.437 | 1.7410 / 52.64 | element 1, asphere |
| 2 | 6.889 | 0.047 | air | asphere |
| 3 | 7.058 | 0.246 | 1.6448 / 22.44 | element 2, asphere |
| 4 | 3.213 | 0.382 | air | asphere |
| 5 | -21.443 | 0.754 | 1.5439 / 55.95 | element 3, asphere |
| 6 | -4.270 | 0.326 | air | asphere |
| 7 | -3.478 | 0.304 | 1.6355 / 23.97 | element 4, asphere |
| 8 | -12.097 | 0.326 | air | asphere |
| 9 | 3.686 | 0.526 | 1.7410 / 52.64 | element 5, asphere |
| 10 | -26.489 | 0.836 | air | asphere |
| 11 | -1.505 | 0.262 | 1.5352 / 56.12 | element 6, asphere |
| 12 | -8.796 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.165 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.54739 | 5.0147E-04 | -6.8324E-03 | -2.3497E-02 | -4.2466E-03 | -8.314E-03 | 8.1663E-03 | -1.0044E-02 |
| 2 | 13.168 | -1.2736E-01 | 8.4639E-02 | -3.8075E-02 | -3.3065E-02 | 9.1287E-03 | 3.7696E-03 | -3.7679E-03 |
| 3 | 31.921 | -1.4871E-01 | 1.9752E-01 | -5.7311E-02 | -2.7017E-02 | 8.3355E-03 | 1.2851E-02 | -8.1207E-03 |
| 4 | 5.7595 | -2.9041E-02 | 7.4E-02 | -2.5261E-02 | 1.8383E-02 | -3.4788E-02 | 4.191E-02 | -1.829E-02 |
| 5 | 0 | -6.3622E-02 | -1.4976E-02 | -1.5067E-02 | -1.1804E-02 | 3.5787E-02 | -1.7509E-02 | 1.8875E-02 |
| 6 | -28.969 | -7.8071E-02 | -1.7736E-02 | 1.1707E-02 | 6.539E-03 | -1.3478E-02 | 9.1582E-03 | -1.0926E-03 |
| 7 | -31.845 | -1.2452E-01 | 7.1637E-02 | -1.3787E-02 | -2.6973E-04 | 2.516E-03 | -1.2755E-03 | 1.0993E-04 |
| 8 | -35.975 | -1.2014E-01 | 5.9895E-02 | -1.2821E-03 | -2.1414E-03 | -3.2226E-04 | 1.1404E-04 | -1.653E-06 |
| 9 | -2.2251 | -6.1851E-02 | 9.9233E-04 | 5.069E-04 | -9.3694E-04 | 5.9735E-04 | -1.913E-04 | 1.87E-05 |
| 10 | 0 | 2.0557E-02 | -2.7882E-02 | 8.9566E-03 | -1.5926E-03 | 1.679E-04 | -1.6536E-05 | 1.1553E-06 |
| 11 | -1.7591 | 2.2183E-02 | -1.5705E-02 | 5.8164E-03 | -9.9042E-04 | 8.9635E-05 | -4.2321E-06 | 8.429E-08 |
| 12 | -12.574 | 4.8907E-03 | -8.2606E-03 | 2.655E-03 | -5.1157E-04 | 5.2724E-05 | -2.6558E-06 | 5.9631E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.285 | mm | 0.0171 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 15, 16.
