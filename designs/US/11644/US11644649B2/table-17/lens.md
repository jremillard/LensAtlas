# Miniature camera lens, 6 elements, 6.02 mm

- lens: US11644649B2/table-17
- source: US11644649B2
- example: Table 17, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.02
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 6.02 mm.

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
- Half field: 23.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6339 | 0.9685 | 1.55 / 56.1 | element 1, asphere |
| 2 | -27.1670 | 0.0423 | air | asphere |
| 3 | 7.0546 | 0.21 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.0274 | 0.2704 | air | asphere |
| 5 | infinity | 0.0462 | air | stop |
| 6 | 2.8511 | 0.21 | 1.55 / 56.1 | element 3, asphere |
| 7 | 2.2916 | 0.3712 | air | asphere |
| 8 | -189.5755 | 0.3516 | 1.65 / 23.5 | element 4, asphere |
| 9 | -5.4105 | 0.7639 | air | asphere |
| 10 | -3.8429 | 0.21 | 1.55 / 56.1 | element 5, asphere |
| 11 | -15.9116 | 1.0144 | air | asphere |
| 12 | -2.3778 | 0.3332 | 1.55 / 56.1 | element 6, asphere |
| 13 | -5.0157 | 0.4172 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.081 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.0223 | -1.1003E-03 | -2.2768E-03 | 5.092E-03 | -8.8843E-03 | 7.4234E-03 | -3.5514E-03 | 6.8455E-04 |
| 2 | -120 | -3.5398E-02 | 1.1453E-01 | -1.3604E-01 | 9.9044E-02 | -4.4816E-02 | 1.1893E-02 | -1.4456E-03 |
| 3 | 2.3534 | -8.1394E-02 | 1.3448E-01 | -1.6993E-02 | -1.1723E-01 | 1.3995E-01 | -7.0811E-02 | 1.2952E-02 |
| 4 | 0.6819 | -4.2393E-02 | 8.3937E-02 | -6.4221E-02 | 7.2807E-01 | -1.777E+00 | 2.0402E+00 | -9.3932E-01 |
| 6 | 3.1436 | -7.5586E-02 | -1.5445E-01 | 1.1027E+00 | -2.8712E+00 | 5.0049E+00 | -4.6807E+00 | 1.6978E+00 |
| 7 | -1.4105 | -6.7543E-02 | -1.4522E-01 | 1.0098E+00 | -2.5128E+00 | 4.2189E+00 | -3.6276E+00 | 1.1445E+00 |
| 8 | 99 | -3.4234E-02 | -4.1064E-02 | -2.1391E-02 | 2.072E-01 | -3.2013E-01 | 3.5377E-01 | -1.499E-01 |
| 9 | 14.708 | -2.0165E-02 | -4.9064E-02 | 2.2026E-02 | -3.8391E-02 | 1.1786E-01 | -1.2843E-01 | 6.2373E-02 |
| 10 | 8.2733 | -6.4545E-02 | -2.448E-01 | 2.7074E-01 | -1.6076E-01 | -7.912E-02 | 1.4239E-01 | -4.2864E-02 |
| 11 | 46.7927 | -1.2535E-02 | -2.2312E-01 | 3.2978E-01 | -3.0281E-01 | 1.764E-01 | -5.4419E-02 | 6.6305E-03 |
| 12 | -1.83 | 4.0365E-02 | -5.7859E-02 | 2.8331E-02 | -3.4661E-03 | -8.4274E-04 | 2.7589E-04 | -2.2237E-05 |
| 13 | -53.2715 | -5.7925E-02 | 1.2632E-02 | -1.6923E-02 | 1.2317E-02 | -3.944E-03 | 6.1567E-04 | -3.8591E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.02 | mm | 0.126 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.2 deg | 2.62 | mm | 0.0262 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 6.014 mm and the rays meet; with
  the printed ones it is 5.905 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
