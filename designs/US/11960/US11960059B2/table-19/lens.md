# Miniature camera lens, 5 elements, 4.18 mm

- lens: US11960059B2/table-19
- source: US11960059B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 5 elements and 10 aspheric surfaces. The focal length is 4.18 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4435 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 3.41.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5541 | 0.787 | 1.55 / 56.1 | element 1, asphere |
| 2 | 12.6542 | 0.0891 | air | asphere |
| 3 | -14.6053 | 0.2439 | 1.67 / 20.4 | element 2, asphere |
| 4 | 6.5104 | 0.3835 | air | asphere |
| 5 | -124.6795 | 0.3773 | 1.68 / 31.4 | element 3, asphere |
| 6 | -84.3354 | 0.5776 | air | asphere |
| 7 | -24.6158 | 0.608 | 1.55 / 56.1 | element 4, asphere |
| 8 | -1.4610 | 0.3806 | air | asphere |
| 9 | -3.9367 | 0.335 | 1.57 / 43 | element 5, asphere |
| 10 | 1.8468 | 0.4566 | air | asphere |
| 11 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.355 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.9399 | 2.4067E-02 | 6.5314E-02 | -2.3773E-01 | 6.17E-01 | -1.0249E+00 | 1.1017E+00 | -7.4869E-01 | 2.9407E-01 | -5.183E-02 |
| 2 | 34.1798 | -6.977E-02 | 2.5891E-02 | 4.0836E-01 | -1.7475E+00 | 4.0287E+00 | -5.7947E+00 | 5.0738E+00 | -2.4679E+00 | 5.0856E-01 |
| 3 | 54.5857 | -8.9141E-02 | 2.8539E-01 | -3.3757E-01 | 3.7903E-01 | -6.4517E-01 | 1.1339E+00 | -1.3203E+00 | 8.5647E-01 | -2.3658E-01 |
| 4 | -99 | 1.6589E-02 | -1.0201E-01 | 2.1387E+00 | -1.0877E+01 | 3.1392E+01 | -5.5226E+01 | 5.8271E+01 | -3.3745E+01 | 8.2136E+00 |
| 5 | -99 | -2.0599E-01 | 3.0602E-01 | -2.5332E+00 | 1.1867E+01 | -3.4153E+01 | 6.0856E+01 | -6.57E+01 | 3.9458E+01 | -1.0129E+01 |
| 6 | 99 | -1.4345E-01 | 5.5452E-03 | 5.6858E-02 | -3.5724E-01 | 9.634E-01 | -1.3934E+00 | 1.1377E+00 | -4.8548E-01 | 8.4664E-02 |
| 7 | 99 | -5.0858E-03 | -1.1638E-02 | -1.4137E-02 | 3.1278E-02 | -4.0568E-02 | 3.0044E-02 | -1.1973E-02 | 2.417E-03 | -1.9442E-04 |
| 8 | -4.2391 | 1.1653E-02 | -3.6481E-02 | 7.5923E-02 | -7.6015E-02 | 4.3627E-02 | -1.455E-02 | 2.7256E-03 | -2.5988E-04 | 9.422E-06 |
| 9 | -9.1558 | -1.3384E-01 | 7.5993E-02 | -1.9341E-02 | -2.2088E-03 | 4.0403E-03 | -1.4807E-03 | 2.6247E-04 | -2.3218E-05 | 8.2127E-07 |
| 10 | -11.1349 | -1.0948E-01 | 6.927E-02 | -3.3707E-02 | 1.1068E-02 | -2.3643E-03 | 2.9613E-04 | -1.633E-05 | -2.3396E-07 | 4.6822E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.18 | mm | 0.0874 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.669 for 1.67 / 20.4 the focal length is 4.177 mm and the rays meet; with the printed ones it is
  4.102 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
