# Miniature camera lens, 6 elements, 4.28 mm

- lens: US11493731B2/table-22
- source: US11493731B2
- example: Table 22, TABLE-US-00022 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.28
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 11 aspheric surfaces. The focal length is 4.28 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 3.63.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6404 | 0.6263 | 1.55 / 56.1 | element 1, asphere |
| 2 | 10.8411 | 0.0465 | air | asphere |
| 3 | 3.6885 | 0.2049 | 1.67 / 20.4 | element 2 |
| 4 | 1.7451 | 0.1528 | air | asphere |
| 5 | infinity | 0.0469 | air | stop |
| 6 | -5.6892 | 0.3461 | 1.55 / 56.1 | element 3, asphere |
| 7 | -2.4523 | 0.0499 | air | asphere |
| 8 | -24.0099 | 0.3465 | 1.67 / 20.4 | element 4, asphere |
| 9 | -8.3378 | 1.0024 | air | asphere |
| 10 | -2.1669 | 0.3065 | 1.65 / 23.5 | element 5, asphere |
| 11 | -1.7584 | 0.7042 | air | asphere |
| 12 | -2.6277 | 0.2478 | 1.54 / 55.7 | element 6, asphere |
| 13 | 7.0732 | 0.3538 | air | asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3531 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.0296 | -2.0817E-03 | 3.9568E-03 | -2.7906E-03 | 8.7845E-04 | 7.2506E-04 | 1.4175E-04 | 2.5376E-04 |
| 2 | 10 | 8.6133E-02 | -2.9341E-01 | 1.1347E+00 | -2.6961E+00 | 3.7818E+00 | -2.8374E+00 | 8.9009E-01 |
| 4 | 1.2074 | 2.9707E-03 | -3.0769E-01 | 8.9952E-01 | 5.0008E+00 | -3.5433E+01 | 7.8993E+01 | -6.1121E+01 |
| 6 | -1.1628 | -4.7928E-02 | 3.8356E-01 | -1.0269E+00 | -2.9588E+00 | 2.7779E+01 | -6.5934E+01 | 5.3873E+01 |
| 7 | 2.7368 | -3.1558E-02 | 3.0829E-02 | 4.7907E-01 | -1.1657E+00 | 1.7497E-01 | 2.2863E+00 | -2.1273E+00 |
| 8 | 1.2347 | -1.141E-01 | 1.2401E-01 | 1.1928E-01 | -8.2838E-01 | 1.3867E+00 | -8.7222E-01 | 1.7502E-01 |
| 9 | 56.2185 | -7.7965E-02 | -1.5973E-02 | 4.8852E-02 | -3.5578E-02 | -2.5461E-02 | 4.8139E-02 | 4.066E-03 |
| 10 | 1.2527 | -9.0989E-02 | 2.5896E-02 | -3.8605E-03 | 3.3027E-03 | -5.9476E-03 | -1.5079E-03 | 2.5546E-03 |
| 11 | -0.7618 | -3.0412E-02 | 2.6098E-02 | 1.4862E-03 | -6.0006E-04 | -3.0753E-04 | -3.0425E-05 | 2.2202E-05 |
| 12 | -2.8585 | 6.796E-04 | 8.444E-04 | 5.6544E-05 | -3.9863E-06 | -1.0622E-06 | -5.5047E-08 | 1.9926E-08 |
| 13 | -10.0001 | -2.8057E-02 | 2.3245E-03 | -1.422E-04 | -2.4462E-05 | -1.2287E-07 | 1.2816E-07 | 3.6232E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.28 | mm | 0.0922 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.545 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.669 for 1.67 / 20.4 the focal length is 4.28 mm
  and the rays meet; with the printed ones it is 4.197 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
