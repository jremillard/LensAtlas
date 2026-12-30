# Miniature camera lens, 6 elements, 6.01 mm

- lens: US11644649B2/table-14
- source: US11644649B2
- example: Table 14, TABLE-US-00014 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.01
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 6.01 mm.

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
| 1 | 1.6780 | 0.8995 | 1.55 / 56.1 | element 1, asphere |
| 2 | -10.6810 | 0.03 | air | asphere |
| 3 | 8.3870 | 0.21 | 1.67 / 20.4 | element 2, asphere |
| 4 | 1.9872 | 0.3089 | air | asphere |
| 5 | infinity | 0.03 | air | stop |
| 6 | 5.9187 | 0.21 | 1.55 / 56.1 | element 3, asphere |
| 7 | 3.8890 | 0.3048 | air | asphere |
| 8 | 5.1204 | 0.3158 | 1.65 / 23.5 | element 4, asphere |
| 9 | 754.6976 | 0.6296 | air | asphere |
| 10 | -21.9559 | 0.21 | 1.55 / 56.1 | element 5, asphere |
| 11 | 7.1971 | 1.3541 | air | asphere |
| 12 | -2.1774 | 0.2933 | 1.55 / 56.1 | element 6, asphere |
| 13 | -4.7195 | 0.4025 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.0914 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2201 | 6.439E-03 | 1.3886E-03 | -1.9669E-04 | 1.0883E-05 | -3.0157E-07 | 4.0953E-09 | -2.1596E-11 |
| 2 | -120 | 6.5711E-02 | -9.9549E-02 | 1.6761E-01 | -1.6695E-01 | 9.5902E-02 | -2.9503E-02 | 3.7718E-03 |
| 3 | 46.1744 | -3.9953E-02 | 8.5056E-02 | -5.7295E-02 | 1.0096E-01 | -1.538E-01 | 1.0455E-01 | -2.6584E-02 |
| 4 | 1.973 | -1.1482E-01 | 2.669E-01 | -2.0747E-01 | 9.8116E-02 | 3.9007E-01 | -7.3055E-01 | 4.0972E-01 |
| 6 | 33.1323 | -1.0205E-01 | 3.6117E-01 | -3.8916E-01 | 4.4257E-01 | -4.6428E-01 | 2.5275E-01 | -4.9087E-02 |
| 7 | -9.86 | -1.4048E-01 | 3.9116E-01 | -2.0966E-01 | -4.772E-01 | 1.2951E+00 | -1.4656E+00 | 6.1785E-01 |
| 8 | 3.0764 | -1.3702E-01 | 2.1885E-01 | -1.9526E-01 | 3.9996E-01 | -6.0772E-01 | 5.0193E-01 | -1.7769E-01 |
| 9 | 99 | -1.1827E-01 | 1.2513E-01 | -7.4847E-02 | 1.6576E-01 | -2.5847E-01 | 2.4848E-01 | -9.008E-02 |
| 10 | 99 | -3.316E-01 | 7.304E-02 | 6.1179E-02 | -2.4415E-01 | 3.2351E-01 | -2.5477E-01 | 7.6085E-02 |
| 11 | -109.1045 | -2.0795E-01 | 9.1843E-02 | 1.0777E-02 | -4.2071E-02 | 2.5504E-02 | -6.5558E-03 | 6.1494E-04 |
| 12 | -0.6709 | -4.6246E-02 | 1.1017E-02 | -5.6883E-04 | 9.5213E-04 | -3.7553E-04 | 5.3741E-05 | -2.7869E-06 |
| 13 | 4.1528 | -7.2364E-02 | 1.6992E-02 | -2.6153E-03 | 2.1871E-04 | -9.4942E-06 | 2.03E-07 | -1.6918E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.01 | mm | 0.126 | printed | TABLE-US-00014 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.2 deg | 2.62 | mm | 0.0262 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 6.008 mm and the rays meet; with
  the printed ones it is 5.895 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
