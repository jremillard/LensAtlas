# Miniature camera lens, 6 elements, 4.28 mm

- lens: US11493731B2/table-19
- source: US11493731B2
- example: Table 19, TABLE-US-00019 in text.md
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
assembly". It has 6 elements and 9 aspheric surfaces. The focal length is 4.28 mm.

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
- Field: image heights up to 3.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5519 | 0.5526 | 1.55 / 56.1 | element 1 |
| 2 | 6.8186 | 0.0504 | air | asphere |
| 3 | 4.4071 | 0.2215 | 1.67 / 20.4 | element 2 |
| 4 | 2.2073 | 0.0685 | air | asphere |
| 5 | infinity | 0.0721 | air | stop |
| 6 | -5.6006 | 0.3314 | 1.55 / 56.1 | element 3, asphere |
| 7 | -2.4776 | 0.0492 | air |  |
| 8 | -14.3912 | 0.3037 | 1.67 / 20.4 | element 4, asphere |
| 9 | -8.2974 | 0.742 | air | asphere |
| 10 | -2.3569 | 0.4804 | 1.65 / 23.5 | element 5, asphere |
| 11 | -2.1099 | 0.6638 | air | asphere |
| 12 | -6.7986 | 0.4795 | 1.54 / 55.7 | element 6, asphere |
| 13 | 3.3533 | 0.3764 | air | asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3748 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 9.9347 | 4.3318E-02 | -2.5124E-01 | 1.1222E+00 | -2.7652E+00 | 3.8315E+00 | -2.7429E+00 | 8.0007E-01 |
| 4 | 1.7212 | 4.3873E-02 | -4.1885E-01 | 1.8361E+00 | 3.909E+00 | -5.4467E+01 | 1.6241E+02 | -1.5844E+02 |
| 6 | -7.8393 | -3.6192E-02 | 2.5336E-01 | -4.5772E-01 | -3.2184E+00 | 2.6918E+01 | -7.341E+01 | 7.7604E+01 |
| 8 | 9.9899 | -3.9427E-02 | -5.5212E-02 | 2.8053E-01 | -8.1812E-01 | 1.3269E+00 | -9.1448E-01 | 2.3291E-01 |
| 9 | 52.6318 | -5.3489E-02 | -2.5244E-02 | 3.1721E-02 | -7.9306E-03 | -1.1449E-02 | 3.3596E-02 | 1.0349E-02 |
| 10 | -5.2718 | -4.408E-02 | -5.9419E-02 | 9.6207E-02 | -1.3922E-01 | 7.8514E-02 | -2.4911E-02 | 5.4569E-03 |
| 11 | 0.1233 | 6.7171E-02 | -2.9492E-03 | -1.0943E-02 | 2.6223E-03 | 9.5348E-04 | -2.7333E-04 | 2.1587E-06 |
| 12 | 2.5028 | -2.3474E-02 | 2.8717E-03 | 3.4854E-04 | -1.1641E-05 | -4.7959E-06 | 2.0251E-07 | 8.8678E-09 |
| 13 | -8.3779 | -3.4044E-02 | 4.4782E-03 | -3.6152E-04 | -3.7528E-05 | 6.0625E-07 | 7.1556E-07 | -1.2791E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.28 | mm | 0.0898 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.545 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.669 for 1.67 / 20.4 the focal length is 4.276 mm
  and the rays meet; with the printed ones it is 4.199 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
