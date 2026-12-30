# Miniature camera lens, 6 elements, 7.24 mm

- lens: US11650398B2/table-10
- source: US11650398B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.24
- half_field_deg: 25.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Camera lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 7.24 mm, with a half field of 25.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 25.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.7778 | 0.3428 | 1.55 / 56.1 | element 1, asphere |
| 2 | 3.7010 | 0.12 | air | asphere |
| 3 | 2.2376 | 0.7656 | 1.55 / 56.1 | element 2, asphere |
| 4 | 13.1085 | 0.0362 | air | asphere |
| 5 | 7.8528 | 0.342 | 1.67 / 20.4 | element 3, asphere |
| 6 | 2.9369 | 0.2986 | air | asphere |
| 7 | infinity | 0.325 | air |  |
| 8 | 76.9729 | 0.3076 | 1.55 / 56.1 | element 4, asphere |
| 9 | 18.4104 | 0.9764 | air | asphere |
| 10 | -7.3316 | 0.4565 | 1.67 / 20.4 | element 5, asphere |
| 11 | -4.0626 | 0.5594 | air | asphere |
| 12 | 11.3366 | 0.4686 | 1.55 / 56.1 | element 6, asphere |
| 13 | 3.1367 | 1.5641 | air | asphere |
| 14 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3397 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.1773E-03 | -1.3097E-02 | 3.2686E-02 | -5.0417E-02 | 4.6184E-02 | -2.442E-02 | 7.2266E-03 | -1.0857E-03 | 6.0962E-05 |
| 2 | 0 | 2.2226E-03 | -2.9026E-02 | 8.0766E-02 | -1.4402E-01 | 1.5891E-01 | -1.0424E-01 | 3.9534E-02 | -8.0164E-03 | 6.729E-04 |
| 3 | -0.1661 | 6.2359E-03 | 6.8323E-04 | -2.8126E-02 | 8.4411E-02 | -1.359E-01 | 1.3068E-01 | -7.4047E-02 | 2.2426E-02 | -2.7863E-03 |
| 4 | 7.582 | -3.7167E-02 | 1.552E-02 | 1.4978E-01 | -4.1233E-01 | 5.3016E-01 | -3.9483E-01 | 1.7229E-01 | -4.0399E-02 | 3.8496E-03 |
| 5 | 24.7744 | -2.843E-02 | 1.4506E-02 | 1.7301E-01 | -4.3816E-01 | 5.2238E-01 | -3.4615E-01 | 1.2377E-01 | -1.8741E-02 | 0 |
| 6 | 3.4371 | 2.2266E-03 | 5.7833E-03 | -7.8619E-03 | 2.461E-01 | -8.455E-01 | 1.3781E+00 | -1.2145E+00 | 5.6658E-01 | -1.1065E-01 |
| 8 | -99 | -5.7341E-02 | -8.1722E-02 | 3.7553E-01 | -9.2151E-01 | 1.4707E+00 | -1.4837E+00 | 9.2398E-01 | -3.2057E-01 | 4.6875E-02 |
| 9 | 87.2913 | -5.3624E-02 | -1.0121E-01 | 3.9998E-01 | -9.0021E-01 | 1.2946E+00 | -1.1642E+00 | 6.3534E-01 | -1.9082E-01 | 2.4053E-02 |
| 10 | 18.5113 | 1.9484E-02 | -7.5597E-02 | 1.0616E-01 | -1.4139E-01 | 1.2177E-01 | -6.6834E-02 | 2.1902E-02 | -3.8215E-03 | 2.7106E-04 |
| 11 | 0 | 2.546E-02 | -4.3646E-02 | 3.094E-02 | -2.3348E-02 | 1.1661E-02 | -3.9405E-03 | 8.3793E-04 | -9.6819E-05 | 4.5566E-06 |
| 12 | 27.7929 | -1.0121E-01 | 1.9199E-02 | -5.3091E-03 | 3.5827E-03 | -2.358E-03 | 7.009E-04 | -1.002E-04 | 6.8997E-06 | -1.8475E-07 |
| 13 | -2.8422 | -1.0796E-01 | 3.611E-02 | -1.0622E-02 | 2.2241E-03 | -3.3832E-04 | 3.3892E-05 | -2.0007E-06 | 6.1455E-08 | -7.4012E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.24 | mm | 0.0991 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 7.245 mm and the rays meet; with the printed ones it is
  7.15 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
