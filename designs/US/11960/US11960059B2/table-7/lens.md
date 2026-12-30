# Miniature camera lens, 5 elements, 3.44 mm

- lens: US11960059B2/table-7
- source: US11960059B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.44 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2944 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 2.83.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4082 | 0.5652 | 1.55 / 56.1 | element 1, asphere |
| 2 | 9.0585 | 0.0537 | air | asphere |
| 3 | 10.2103 | 0.242 | 1.67 / 20.4 | element 2, asphere |
| 4 | 3.0844 | 0.3265 | air | asphere |
| 5 | -16.5544 | 0.4843 | 1.53 / 55.8 | element 3, asphere |
| 6 | -11.2906 | 0.4116 | air | asphere |
| 7 | 7.7012 | 0.6448 | 1.55 / 56.1 | element 4, asphere |
| 8 | -1.3207 | 0.2505 | air | asphere |
| 9 | -3.2838 | 0.34 | 1.57 / 36 | element 5, asphere |
| 10 | 1.3657 | 0.4124 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.2891 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.0186 | 5.1566E-02 | 1.4673E-02 | -6.5029E-02 | 4.2156E-01 | -1.0945E+00 | 1.3078E+00 | -6.2619E-01 |
| 2 | -13 | -2.1089E-01 | 4.9427E-01 | -3.6864E-01 | -1.053E+00 | 3.2824E+00 | -3.8551E+00 | 1.5968E+00 |
| 3 | -10.3788 | -2.6572E-01 | 6.4232E-01 | 1.9202E-02 | -3.1939E+00 | 7.6235E+00 | -7.9527E+00 | 3.1197E+00 |
| 4 | -4.9256 | -1.0261E-01 | 5.2598E-01 | -1.1788E+00 | 3.1901E+00 | -6.7419E+00 | 8.2526E+00 | -4.0086E+00 |
| 5 | 0 | -2.468E-01 | -7.9032E-02 | 6.2577E-01 | -3.024E+00 | 6.5838E+00 | -7.6867E+00 | 3.988E+00 |
| 6 | -9.5449 | -2.1478E-01 | -1.2928E-02 | -1.4057E-02 | -2.784E-02 | 1.2481E-01 | -1.7252E-01 | 1.0281E-01 |
| 7 | 0 | -5.8109E-03 | -1.0065E-01 | 1.2926E-01 | -1.6472E-01 | 1.1209E-01 | -3.5401E-02 | 4.0459E-03 |
| 8 | -9.1914 | -1.0388E-01 | 1.7424E-01 | -1.9435E-01 | 1.3988E-01 | -5.6196E-02 | 1.1527E-02 | -9.5582E-04 |
| 9 | -1.7572 | -2.0415E-01 | 4.3518E-02 | 7.7462E-02 | -5.0767E-02 | 1.3294E-02 | -1.6492E-03 | 7.9065E-05 |
| 10 | -9.8056 | -1.51E-01 | 8.8276E-02 | -3.4184E-02 | 8.169E-03 | -1.193E-03 | 9.5133E-05 | -2.8875E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.44 | mm | 0.0819 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.53 / 55.8,
  1.545 for 1.55 / 56.1, 1.667 for 1.67 / 20.4 the focal length is 3.435 mm and the rays meet; with
  the printed ones it is 3.367 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
