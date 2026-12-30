# Miniature camera lens, 6 elements, 4.55 mm, f/1.81

- lens: US11635588B2/table-20
- source: US11635588B2
- example: Table 20, TABLE-US-00020 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.55
- f_number: 1.81
- half_field_deg: 40.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.55 mm at f/1.81, with a
half field of 40.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5748 behind surface 1, as printed in the patent.
- F-number 1.81 (focal length divided by entrance pupil diameter).
- Half field: 40.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6132 | 0.7993 | 1.55 / 56.1 | element 1, asphere |
| 2 | 4.6439 | 0.1311 | air | asphere |
| 3 | 12.3109 | 0.25 | 1.67 / 20.4 | element 2, asphere |
| 4 | 4.7796 | 0.1791 | air | asphere |
| 5 | 5.6326 | 0.3265 | 1.55 / 56.1 | element 3, asphere |
| 6 | 12.0275 | 0.3309 | air | asphere |
| 7 | -186.0666 | 0.2567 | 1.65 / 23.5 | element 4, asphere |
| 8 | 550.0000 | 0.3855 | air | asphere |
| 9 | -1091.7948 | 0.6832 | 1.67 / 20.4 | element 5, asphere |
| 10 | 1044.5261 | 0.1124 | air | asphere |
| 11 | 2.6308 | 0.7721 | 1.64 / 55.7 | element 6, asphere |
| 12 | 1.6634 | 0.4357 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.4304 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0081 | -3.2438E-03 | 2.0826E-02 | -6.0114E-02 | 1.0464E-01 | -1.0345E-01 | 5.1445E-02 | -6.896E-03 | -3.7349E-03 | 9.6387E-04 |
| 2 | 0 | -3.2742E-02 | 1.0523E-02 | -8.2761E-02 | 2.8686E-01 | -6.0252E-01 | 7.6472E-01 | -5.7763E-01 | 2.3899E-01 | -4.1704E-02 |
| 3 | -61.2814 | -5.9275E-02 | 8.9399E-02 | -2.9255E-01 | 1.081E+00 | -2.3905E+00 | 3.1836E+00 | -2.5134E+00 | 1.0865E+00 | -1.9798E-01 |
| 4 | -3.1061 | -2.7625E-02 | 9.816E-02 | -2.0094E-01 | 7.233E-01 | -1.5809E+00 | 2.1449E+00 | -1.7432E+00 | 7.7581E-01 | -1.3509E-01 |
| 5 | 6.054 | -5.7E-02 | 8.4159E-02 | -3.8156E-01 | 8.2282E-01 | -9.6236E-01 | 2.7441E-01 | 6.4922E-01 | -7.6219E-01 | 2.6517E-01 |
| 6 | 11.5319 | -2.6777E-02 | -8.4994E-02 | 3.6619E-01 | -1.1126E+00 | 2.029E+00 | -2.3853E+00 | 1.7631E+00 | -7.5215E-01 | 1.4266E-01 |
| 7 | -99 | -4.7187E-02 | -3.357E-01 | 9.2045E-01 | -1.6384E+00 | 2.0013E+00 | -1.6669E+00 | 9.1263E-01 | -2.9969E-01 | 4.4476E-02 |
| 8 | 99 | 1.1199E-02 | -4.3097E-01 | 8.6773E-01 | -1.086E+00 | 8.8402E-01 | -4.4361E-01 | 1.3006E-01 | -2.012E-02 | 1.2315E-03 |
| 9 | -99 | 1.4871E-01 | -2.9537E-01 | 2.9854E-01 | -2.3436E-01 | 1.3185E-01 | -4.8713E-02 | 1.1017E-02 | -1.3712E-03 | 7.1562E-05 |
| 10 | 99 | 9.8026E-02 | -1.1275E-01 | 6.2612E-02 | -2.7175E-02 | 9.3224E-03 | -2.2754E-03 | 3.5547E-04 | -3.1419E-05 | 1.1901E-06 |
| 11 | -1.0564 | -1.8431E-01 | 7.6164E-02 | -3.545E-02 | 1.3599E-02 | -3.2768E-03 | 4.7982E-04 | -4.1985E-05 | 2.033E-06 | -4.2145E-08 |
| 12 | -1.0023 | -2.057E-01 | 1.0965E-01 | -5.1901E-02 | 1.7209E-02 | -3.7629E-03 | 5.2739E-04 | -4.5314E-05 | 2.1662E-06 | -4.4048E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.55 | mm | 0.0583 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 4.555 mm and the rays meet; with
  the printed ones it is 4.499 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- The patent prints A20 of surface 2 without the minus sign. With it the rays meet over nearly the
  whole field, without it they do not.
