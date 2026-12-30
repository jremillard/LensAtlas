# Miniature camera lens, 10 elements, 7.58 mm, f/2

- lens: US12000988B2/table-1
- source: US12000988B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.58
- f_number: 2
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Camera lens group". It
has 10 elements and 20 aspheric surfaces. The focal length is 7.58 mm at f/2, with a half field of
37.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5101 behind surface 1, as printed in the patent.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.3625 | 1 | 1.55 / 56.1 | element 1, asphere |
| 2 | 11.8333 | 0.119 | air | asphere |
| 3 | 23.8270 | 0.28 | 1.67 / 20.4 | element 2, asphere |
| 4 | 18.7517 | 0.0777 | air | asphere |
| 5 | 45.3748 | 0.33 | 1.67 / 20.4 | element 3, asphere |
| 6 | 8.1557 | 0.0282 | air | asphere |
| 7 | 4.0785 | 0.665 | 1.55 / 56.1 | element 4, asphere |
| 8 | 13.0402 | 0.3196 | air | asphere |
| 9 | 7.4681 | 0.33 | 1.67 / 20.4 | element 5, asphere |
| 10 | 7.4809 | 0.5689 | air | asphere |
| 11 | -5.2399 | 0.33 | 1.55 / 56.1 | element 6, asphere |
| 12 | -4.2910 | 0.04 | air | asphere |
| 13 | -75.9387 | 0.5828 | 1.68 / 19.2 | element 7, asphere |
| 14 | -15.4306 | 0.7764 | air | asphere |
| 15 | -16.4199 | 0.48 | 1.67 / 20.4 | element 8, asphere |
| 16 | -19.4092 | 0.5491 | air | asphere |
| 17 | -4.4448 | 0.56 | 1.62 / 23.5 | element 9, asphere |
| 18 | -7.6273 | 0.2918 | air | asphere |
| 19 | -5.5458 | 0.55 | 1.55 / 56.1 | element 10, asphere |
| 20 | 19.6672 | 0.2327 | air | asphere |
| 21 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 22 | infinity | 0.3787 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.4483 | -1.4948E-03 | -1.0414E-03 | 7.1033E-04 | -8.0201E-04 | 5.323E-04 | -2.1493E-04 | 5.1958E-05 | -6.7735E-06 | 3.6604E-07 |
| 2 | -70.2209 | 6.0169E-03 | -2.0796E-02 | 2.1641E-02 | -1.3662E-02 | 5.5191E-03 | -1.3643E-03 | 1.9544E-04 | -1.424E-05 | 3.5522E-07 |
| 3 | -99 | 8.0252E-03 | -3.5696E-02 | 5.1437E-02 | -3.9592E-02 | 1.8171E-02 | -5.0706E-03 | 8.3909E-04 | -7.5422E-05 | 2.8198E-06 |
| 4 | 84.9914 | 7.7738E-03 | -4.2233E-02 | 8.0176E-02 | -7.1386E-02 | 3.3734E-02 | -8.7132E-03 | 1.1472E-03 | -5.5473E-05 | -8.5064E-07 |
| 5 | 99 | 1.7547E-02 | -3.2131E-02 | 5.5466E-02 | -5.1856E-02 | 2.5955E-02 | -7.0452E-03 | 9.7963E-04 | -5.3952E-05 | -1.5944E-07 |
| 6 | -36.656 | 2.2184E-02 | -3.7801E-02 | 4.6588E-02 | -4.1093E-02 | 2.4854E-02 | -9.697E-03 | 2.3355E-03 | -3.2001E-04 | 1.9239E-05 |
| 7 | 0.8723 | -2.789E-03 | -2.7736E-02 | 3.8217E-02 | -3.1352E-02 | 1.7797E-02 | -6.7616E-03 | 1.6263E-03 | -2.228E-04 | 1.3161E-05 |
| 8 | 37.8255 | -1.7648E-02 | -7.4677E-04 | -2.0325E-03 | 2.3367E-03 | -1.0247E-03 | 5.7497E-05 | 1.2369E-04 | -4.1716E-05 | 4.0549E-06 |
| 9 | -12.8419 | -2.2504E-02 | -4.3248E-03 | -2.8816E-04 | 1.6554E-03 | 5.9377E-05 | -5.4591E-04 | 3.1197E-04 | -8.0762E-05 | 7.8286E-06 |
| 10 | -79.1084 | 7.6915E-03 | -1.8685E-02 | 1.2341E-02 | -9.0251E-03 | 6.9917E-03 | -3.6492E-03 | 1.1804E-03 | -2.1175E-04 | 1.577E-05 |
| 11 | 2.8275 | -1.603E-03 | 1.943E-02 | -1.5756E-02 | 7.1211E-03 | -2.5852E-03 | 8.8844E-04 | -2.7409E-04 | 5.7218E-05 | -5.3761E-06 |
| 12 | -0.0608 | 4.3641E-03 | 7.5875E-03 | 3.5841E-03 | -8.837E-03 | 6.4107E-03 | -2.5188E-03 | 5.7232E-04 | -7.1171E-05 | 3.7635E-06 |
| 13 | 99 | 6.7436E-03 | -2.0069E-02 | 1.7623E-02 | -1.1265E-02 | 4.8033E-03 | -1.286E-03 | 2.0767E-04 | -1.8492E-05 | 6.8723E-07 |
| 14 | 15.3613 | 8.1161E-03 | -1.8757E-02 | 1.1739E-02 | -5.4793E-03 | 1.7314E-03 | -3.5415E-04 | 4.5833E-05 | -3.4323E-06 | 1.1211E-07 |
| 15 | -50.8064 | -5.1449E-03 | -1.8385E-02 | 8.6544E-03 | -2.4653E-03 | 3.1301E-04 | 1.9862E-05 | -1.0688E-05 | 1.1655E-06 | -4.3676E-08 |
| 16 | 33.6141 | 3.7847E-03 | -1.6619E-02 | 7.4834E-03 | -1.9045E-03 | 3.0934E-04 | -3.2612E-05 | 2.2164E-06 | -9.1579E-08 | 1.7924E-09 |
| 17 | 0.0157 | 2.0545E-02 | -1.3323E-02 | 2.8069E-03 | 3.0257E-04 | -2.6007E-04 | 5.2019E-05 | -5.0589E-06 | 2.4728E-07 | -4.8679E-09 |
| 18 | 0.9507 | 2.7788E-02 | -1.412E-02 | 3.7334E-03 | -5.9416E-04 | 5.5463E-05 | -2.77E-06 | 5.0019E-08 | 1.0438E-09 | -4.0571E-11 |
| 19 | -2.2568 | 1.1786E-02 | -4.4669E-03 | 9.3638E-04 | -1.0947E-04 | 7.8485E-06 | -3.5355E-07 | 9.7358E-09 | -1.4922E-10 | 9.7034E-13 |
| 20 | 11.521 | -1.1154E-02 | 2.5811E-03 | -5.168E-04 | 7.0211E-05 | -6.009E-06 | 3.1805E-07 | -1.0081E-08 | 1.7509E-10 | -1.2809E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.58 | mm | 0.17 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.545 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4, 1.678 for 1.68 / 19.2 the focal length is 7.577 mm and the rays meet; with
  the printed ones it is 7.423 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
