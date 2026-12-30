# Miniature camera lens, 6 elements, 5.99 mm

- lens: US11709349B2/table-19
- source: US11709349B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.99
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 5.99 mm, with a half
field of 6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5528 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 24 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6012 | 0.8664 | 1.55 / 56.1 | element 1, asphere |
| 2 | -7.5182 | 0.0596 | air | asphere |
| 3 | 63.2537 | 0.2336 | 1.67 / 20.4 | element 2, asphere |
| 4 | 3.3875 | 0.484 | air | asphere |
| 5 | 37.5835 | 0.2245 | 1.55 / 56.1 | element 3, asphere |
| 6 | 4.9417 | 0.5189 | air | asphere |
| 7 | 12160.1400 | 0.3462 | 1.65 / 23.5 | element 4, asphere |
| 8 | -5.9176 | 0.1003 | air | asphere |
| 9 | -2.2708 | 0.2067 | 1.55 / 56.1 | element 5, asphere |
| 10 | -11.3815 | 0.8688 | air | asphere |
| 11 | -5.2026 | 0.704 | 1.55 / 56.1 | element 6, asphere |
| 12 | -11.4616 | 0.272 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.415 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0658 | -7.68E-03 | -9.89E-03 | 2.9621E-02 | -9.908E-02 | 1.8096E-01 | -2.0051E-01 | 1.3209E-01 | -4.791E-02 | 7.423E-03 |
| 2 | 0.0891 | 3.8499E-02 | -2.879E-02 | 8.2788E-02 | -1.7719E-01 | 2.3175E-01 | -1.9922E-01 | 1.1545E-01 | -4.145E-02 | 7.058E-03 |
| 3 | 99 | 3.7339E-02 | 1.2174E-02 | 6.4553E-02 | -1.571E-01 | 1.0184E-01 | 5.1506E-02 | -1.1692E-01 | 6.6856E-02 | -1.34E-02 |
| 4 | 5.6013 | 1.9274E-02 | 7.42E-02 | -9.404E-02 | 4.6794E-01 | -1.4671E+00 | 2.4798E+00 | -2.388E+00 | 1.2205E+00 | -2.5692E-01 |
| 5 | -99 | 5.6174E-02 | 9.656E-02 | 3.8259E-01 | -2.1246E+00 | 6.1582E+00 | -1.074E+01 | 1.1292E+01 | -6.5705E+00 | 1.6387E+00 |
| 6 | -8.5851 | -1.359E-02 | 1.7114E-01 | -4.4088E-01 | 1.8177E+00 | -5.4216E+00 | 1.0318E+01 | -1.1865E+01 | 7.5596E+00 | -2.0315E+00 |
| 7 | 99 | -2.0709E-01 | -2.6925E-01 | 9.2728E-01 | -4.1921E+00 | 1.0678E+01 | -1.6849E+01 | 1.5528E+01 | -8.0255E+00 | 1.9367E+00 |
| 8 | 21.7627 | -1.3564E-01 | -2.9697E-01 | 1.0032E+00 | -3.1505E+00 | 7.7141E+00 | -1.2495E+01 | 1.1976E+01 | -6.1355E+00 | 1.3046E+00 |
| 9 | 3.2108 | 4.3101E-02 | -1.6864E-01 | 6.8288E-01 | -1.5895E+00 | 3.4512E+00 | -5.9464E+00 | 6.1531E+00 | -3.2934E+00 | 7.0283E-01 |
| 10 | 11.6369 | 5.0265E-02 | -2.246E-02 | 1.6186E-01 | -3.8467E-01 | 4.0989E-01 | -2.4285E-01 | 8.2984E-02 | -1.533E-02 | 1.186E-03 |
| 11 | -42.3966 | -7.476E-02 | 2.8899E-02 | -2.72E-03 | -9E-04 | 6.19E-04 | -2.3E-04 | 4.91E-05 | -5.3E-06 | 2.25E-07 |
| 12 | 15.2044 | -5.975E-02 | 3.422E-03 | 2.323E-03 | -6.4E-04 | -3.9E-04 | 2.9E-04 | -8.6E-05 | 1.31E-05 | -8E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.99 | mm | 0.0979 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 5.99 mm and the rays meet; with the printed ones it is
  5.901 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
