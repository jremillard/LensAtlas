# Miniature camera lens, 5 elements, 5.48 mm

- lens: US11372208B2/table-16
- source: US11372208B2
- example: Table 16, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.48
- half_field_deg: 30.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Imaging lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 5.48 mm, with a half field of 30.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4258 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 30.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4683 | 0.6348 | 1.55 / 56.1 | element 1, asphere |
| 2 | 21.1825 | 0.2354 | air | asphere |
| 3 | -5.4451 | 0.23 | 1.64 / 23.5 | element 2, asphere |
| 4 | 5.1596 | 0.3624 | air | asphere |
| 5 | 14.2688 | 0.2437 | 1.67 / 20.4 | element 3, asphere |
| 6 | -50.0483 | 1.1862 | air | asphere |
| 7 | 2.6197 | 0.3041 | 1.55 / 56.1 | element 4, asphere |
| 8 | 1.7671 | 0.5157 | air | asphere |
| 9 | 10.3430 | 0.6125 | 1.64 / 23.5 | element 5, asphere |
| 10 | 5.5520 | 0.0952 | air | asphere |
| 11 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -9.7869 | 3.9105E-01 | -6.8508E-01 | 1.5736E+00 | -3.0977E+00 | 4.6725E+00 | -4.927431937E+00 | 3.3763E+00 | -1.341E+00 | 2.3444E-01 |
| 2 | 99 | -4.0284E-03 | 5.9779E-02 | -2.6972E-01 | 9.6042E-01 | -2.2396E+00 | 3.33486289E+00 | -3.0553E+00 | 1.5723E+00 | -3.4812E-01 |
| 3 | 0.7125 | 1.0186E-02 | 1.0152E-01 | -3.3517E-02 | -4.2581E-01 | 1.2888E+00 | -1.886534514E+00 | 1.5203E+00 | -6.2199E-01 | 8.9603E-02 |
| 4 | -82.9669 | 6.9879E-02 | 1.0726E-01 | -3.0311E-01 | 1.162E+00 | -2.8741E+00 | 4.677031086E+00 | -4.5773E+00 | 2.4657E+00 | -5.515E-01 |
| 5 | 99 | -1.2953E-01 | 1.0669E-01 | -1.4059E-01 | 5.7399E-01 | -1.2193E+00 | 1.827854006E+00 | -1.8044E+00 | 1.0175E+00 | -2.5035E-01 |
| 6 | -99 | -7.6873E-02 | 1.1889E-01 | -2.169E-01 | 6.3079E-01 | -9.9941E-01 | 1.079442954E+00 | -7.8656E-01 | 3.557E-01 | -7.8761E-02 |
| 7 | -4.5386 | -1.0012E-01 | -4.801E-02 | 6.2744E-02 | -6.1166E-02 | 4.9087E-02 | -2.7798623E-02 | 9.7394E-03 | -1.8271E-03 | 1.3894E-04 |
| 8 | -3.0995 | -6.1333E-02 | -3.5985E-02 | 4.6006E-02 | -2.7365E-02 | 1.0159E-02 | -2.570854E-03 | 4.2801E-04 | -4.0305E-05 | 1.523E-06 |
| 9 | -2.5613 | -7.311E-02 | 5.2005E-02 | -2.8514E-02 | 1.2435E-02 | -4.1028E-03 | 9.12179E-04 | -1.2445E-04 | 9.3579E-06 | -2.9779E-07 |
| 10 | -88.8291 | -4.6777E-02 | 3.1767E-03 | 5.1824E-03 | -3.9358E-03 | 1.6109E-03 | -3.87498E-04 | 5.3577E-05 | -3.9188E-06 | 1.1707E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.48 | mm | 0.182 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.644 for 1.64 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 5.479 mm and the rays meet; with
  the printed ones it is 5.311 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- The patent prints A16 of surface 4 without the minus sign. With it the rays meet over nearly the
  whole field, without it they do not, and the other examples have it negative.
