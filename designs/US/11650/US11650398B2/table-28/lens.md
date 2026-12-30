# Miniature camera lens, 6 elements, 6.7 mm

- lens: US11650398B2/table-28
- source: US11650398B2
- example: Table 28, TABLE-US-00028 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.7
- half_field_deg: 28
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Camera lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 6.7 mm, with a half field of 28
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
- Half field: 28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.7881 | 0.3428 | 1.55 / 56.1 | element 1, asphere |
| 2 | 3.8778 | 0.12 | air | asphere |
| 3 | 2.5073 | 0.8432 | 1.55 / 56.1 | element 2, asphere |
| 4 | -62.4713 | 0.1255 | air | asphere |
| 5 | -169.0000 | 0.342 | 1.67 / 20.4 | element 3, asphere |
| 6 | 4.6118 | 0.2397 | air | asphere |
| 7 | infinity | 0.3723 | air |  |
| 8 | 13.5935 | 0.242 | 1.55 / 56.1 | element 4, asphere |
| 9 | 12.1952 | 1.0364 | air | asphere |
| 10 | -10.3543 | 0.5205 | 1.67 / 20.4 | element 5, asphere |
| 11 | -4.8790 | 0.4684 | air | asphere |
| 12 | 10.9479 | 0.3 | 1.55 / 56.1 | element 6, asphere |
| 13 | 2.3093 | 1.0335 | air | asphere |
| 14 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3137 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -9.1489E-03 | -1.1224E-02 | 8.7309E-03 | 2.9554E-03 | -1.0388E-02 | 8.1103E-03 | -2.9589E-03 | 5.0434E-04 | -3.1842E-05 |
| 2 | 0 | 1.7356E-03 | -7.6954E-02 | 1.85E-01 | -2.4009E-01 | 2.0075E-01 | -1.1154E-01 | 4.0474E-02 | -8.7078E-03 | 8.2983E-04 |
| 3 | 0.0529 | 9.672E-03 | -6.3209E-02 | 1.6937E-01 | -2.3443E-01 | 2.044E-01 | -1.1811E-01 | 4.4064E-02 | -9.5065E-03 | 8.6928E-04 |
| 4 | -3.6714 | -3.4085E-02 | 4.3294E-02 | -2.3869E-03 | -6.3522E-02 | 6.853E-02 | -2.5048E-02 | -1.2016E-03 | 2.7514E-03 | -4.6567E-04 |
| 5 | -99 | -3.4448E-02 | 5.8583E-02 | 7.9869E-02 | -3.0092E-01 | 3.7915E-01 | -2.412E-01 | 7.7522E-02 | -1.0025E-02 | 0 |
| 6 | 3.9653 | -2.6596E-02 | 1.0363E-01 | -2.8762E-01 | 9.7574E-01 | -2.1408E+00 | 2.8231E+00 | -2.161E+00 | 8.8703E-01 | -1.5133E-01 |
| 8 | 75.6813 | -1.0111E-01 | 2.0132E-02 | 7.7558E-02 | 2.3591E-02 | -3.8538E-01 | 8.0426E-01 | -7.9776E-01 | 3.9482E-01 | -7.8592E-02 |
| 9 | 98.5449 | -9.1072E-02 | 1.2314E-02 | 1.2543E-01 | -2.7581E-01 | 4.185E-01 | -4.0853E-01 | 2.5256E-01 | -9.089E-02 | 1.4296E-02 |
| 10 | 39.0937 | -1.3367E-02 | -8.2363E-02 | 1.1356E-01 | -1.2891E-01 | 9.7886E-02 | -4.8868E-02 | 1.4564E-02 | -2.2729E-03 | 1.4103E-04 |
| 11 | 0 | 3.7749E-03 | -7.9163E-02 | 9.025E-02 | -7.2746E-02 | 3.9043E-02 | -1.3903E-02 | 3.0283E-03 | -3.5571E-04 | 1.7092E-05 |
| 12 | 23.4184 | -2.3246E-01 | 9.7646E-02 | -1.6782E-02 | -2.0873E-03 | 1.0292E-03 | -6.9418E-05 | -1.0303E-05 | 1.5708E-06 | -5.7442E-08 |
| 13 | -14.4051 | -1.4178E-01 | 6.9777E-02 | -2.1652E-02 | 4.1266E-03 | -4.8411E-04 | 3.1075E-05 | -7.922E-07 | -9.5859E-09 | 6.1369E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.7 | mm | 0.103 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 6.706 mm and the rays meet; with the printed ones it is
  6.607 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
