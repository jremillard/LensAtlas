# Miniature camera lens, 6 elements, 5.99 mm

- lens: US11644649B2/table-20
- source: US11644649B2
- example: Table 20, TABLE-US-00020 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.99
- half_field_deg: 23.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 5.99 mm.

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
- Half field: 23.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8565 | 0.642 | 1.55 / 56.1 | element 1, asphere |
| 2 | 12.0101 | 0.03 | air | asphere |
| 3 | 5.4691 | 0.21 | 1.67 / 20.4 | element 2, asphere |
| 4 | 5.3853 | 0.2014 | air | asphere |
| 5 | infinity | 0.0603 | air | stop |
| 6 | 9.5997 | 0.2684 | 1.55 / 56.1 | element 3, asphere |
| 7 | 6.1044 | 0.3018 | air | asphere |
| 8 | -6.0606 | 0.7058 | 1.65 / 23.5 | element 4, asphere |
| 9 | -4.9382 | 0.9357 | air | asphere |
| 10 | -2.4021 | 0.21 | 1.55 / 56.1 | element 5, asphere |
| 11 | -6.9951 | 0.9098 | air | asphere |
| 12 | -2.2283 | 0.4831 | 1.55 / 56.1 | element 6, asphere |
| 13 | -6.7231 | 0.1757 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.1759 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.2278 | 1.8909E-03 | -2.8282E-02 | 1.0476E-01 | -1.8483E-01 | 1.7713E-01 | -8.9531E-02 | 1.8692E-02 |
| 2 | 48.7879 | -9.8082E-02 | 5.1415E-01 | -1.3984E+00 | 2.0917E+00 | -1.7638E+00 | 7.8582E-01 | -1.4238E-01 |
| 3 | 5.1133 | -1.2271E-01 | 5.693E-01 | -1.7477E+00 | 3.0032E+00 | -2.816E+00 | 1.3714E+00 | -2.7322E-01 |
| 4 | 7.1211 | -2.9081E-02 | 1.7538E-01 | -7.2322E-01 | 1.9002E+00 | -2.3812E+00 | 1.5699E+00 | -4.513E-01 |
| 6 | 93.6492 | -4.2861E-02 | 1.0303E-01 | -4.3286E-01 | 1.8696E+00 | -3.2574E+00 | 2.7821E+00 | -9.44E-01 |
| 7 | -93.6044 | -5.4175E-02 | -4.4204E-02 | 1.2262E-01 | 3.2198E-01 | -9.244E-01 | 9.364E-01 | -2.7434E-01 |
| 8 | 7.2265 | -7.124E-02 | -2.6216E-02 | 1.1023E-01 | -1.1853E-01 | 5.0719E-02 | 5.6533E-02 | -4.0307E-02 |
| 9 | -5.6887 | -1.76E-02 | 1.2424E-02 | -3.1222E-02 | 5.7433E-02 | -4.0277E-02 | 6.0797E-03 | 1.9906E-03 |
| 10 | 3.4459 | 3.4609E-02 | -1.8041E-01 | 1.4023E-01 | -5.3495E-02 | -3.8988E-02 | 5.5693E-02 | -2.2848E-02 |
| 11 | -26.4291 | 5.8053E-02 | -1.6735E-01 | 1.6432E-01 | -1.0233E-01 | 4.3565E-02 | -1.0226E-02 | 8.9608E-04 |
| 12 | -0.4123 | 2.7352E-02 | -5.2625E-02 | 5.0675E-02 | -3.2122E-02 | 1.2698E-02 | -2.5636E-03 | 2.0125E-04 |
| 13 | 0.4129 | -4.4138E-02 | -2.9895E-02 | 3.1213E-02 | -1.7025E-02 | 5.4062E-03 | -9.5459E-04 | 7.1443E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.99 | mm | 0.101 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 5.998 mm and the rays meet; with
  the printed ones it is 5.898 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
- Field: the patent also prints the image height 2.62 mm.
