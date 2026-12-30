# Miniature camera lens, 6 elements, 1.06 mm, f/2.2

- lens: US10901185B2/table-10
- source: US10901185B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.06
- f_number: 2.2
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging
system". It has 6 elements and 10 aspheric surfaces. The focal length is 1.06 mm at f/2.2, with a
half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.5914 | 0.45 | 1.59 / 58.3 | element 1 |
| 2 | 1.0400 | 0.7805 | air |  |
| 3 | -4.9717 | 1 | 1.67 / 20.4 | element 2, asphere |
| 4 | -3.5340 | 0.0748 | air | asphere |
| 5 | infinity | 0.0567 | air | stop |
| 6 | 1.2261 | 0.6215 | 1.55 / 56.1 | element 3, asphere |
| 7 | -0.6181 | 0.0532 | air | asphere |
| 8 | -0.9625 | 0.22 | 1.65 / 23.5 | element 4, asphere |
| 9 | 1.1319 | 0.0733 | air | asphere |
| 10 | 1.7601 | 0.5023 | 1.55 / 56.1 | element 5, asphere |
| 11 | -4.2765 | 0.3101 | air | asphere |
| 12 | 0.8652 | 0.3269 | 1.54 / 55.9 | element 6, asphere |
| 13 | 1.0954 | 0.5504 | air | asphere |
| 14 | infinity | 0.2096 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.1222 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -27.0475 | -9.8723E-02 | -1.603E-01 | 6.7445E-01 | -7.5105E-02 | -9.6099E+00 | 4.1525E+01 | -8.2963E+01 | 8.2408E+01 | -3.2719E+01 |
| 4 | -0.1311 | -2.2667E-01 | -1.2518E+00 | 3.9107E+01 | -3.8552E+02 | 1.9682E+03 | -4.6512E+03 | 1.1072E+03 | 1.3913E+04 | -1.6819E+04 |
| 6 | -2.9227 | -2.7251E-01 | 1.7208E+00 | -2.5223E+01 | 3.2145E+02 | -2.7804E+03 | 1.5109E+04 | -4.9831E+04 | 9.0347E+04 | -6.861E+04 |
| 7 | -1.9448 | 1.9199E+00 | -2.1534E+01 | 1.5776E+02 | -9.1766E+02 | 4.134E+03 | -1.3392E+04 | 2.8173E+04 | -3.3804E+04 | 1.7423E+04 |
| 8 | -7.3665 | 9.7723E-01 | -1.4612E+01 | 8.1274E+01 | -2.4446E+02 | 3.43E+02 | 3.3224E+02 | -3.0699E+03 | 7.1577E+03 | -6.119E+03 |
| 9 | -3.7225 | -8.7971E-01 | 8.8871E+00 | -6.5963E+01 | 3.3416E+02 | -1.1297E+03 | 2.5532E+03 | -3.7557E+03 | 3.2752E+03 | -1.2864E+03 |
| 10 | -6.5089 | -1.1781E+00 | 1.0465E+01 | -6.0959E+01 | 2.5295E+02 | -7.6055E+02 | 1.6531E+03 | -2.4298E+03 | 2.1181E+03 | -8.169E+02 |
| 11 | 25.1046 | -9.9933E-01 | 4.4231E+00 | -2.5009E+01 | 1.2971E+02 | -4.4886E+02 | 9.8722E+02 | -1.3347E+03 | 1.0278E+03 | -3.483E+02 |
| 12 | -2.9139 | -4.0599E-01 | 1.84E+00 | -1.7043E+01 | 6.4576E+01 | -1.3202E+02 | 1.5895E+02 | -1.1268E+02 | 4.3588E+01 | -7.1141E+00 |
| 13 | -0.3646 | 3.138E-01 | -3.7091E+00 | 8.8798E+00 | -1.2177E+01 | 1.0479E+01 | -5.8431E+00 | 2.1001E+00 | -4.4991E-01 | 4.3036E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.06 | mm | 0.0111 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 1.062 mm
  and the rays meet; with the printed ones it is 1.054 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
