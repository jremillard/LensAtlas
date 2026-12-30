# Wide-angle lens, 6 elements, 2.29 mm, f/0.94

- lens: US11719912B2/table-7
- source: US11719912B2
- example: Table 7, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.29
- f_number: 0.94
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system". It
has 6 elements and 12 aspheric surfaces. The focal length is 2.29 mm at f/0.94, with a half field of
65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 0.94 (focal length divided by entrance pupil diameter).
- Half field: 65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.2536 | 0.6673 | 1.54 / 55.9 | element 1, asphere |
| 2 | 1.9314 | 1.1113 | air | asphere |
| 3 | 4.4042 | 1.5621 | 1.65 / 23.5 | element 2, asphere |
| 4 | 10.2825 | 0.1936 | air | asphere |
| 5 | infinity | -0.0927 | air | stop |
| 6 | 2.0467 | 0.8786 | 1.55 / 56.1 | element 3, asphere |
| 7 | -3.3915 | 0.1777 | air | asphere |
| 8 | -3.4929 | 0.3978 | 1.67 / 20.3 | element 4, asphere |
| 9 | -87.9765 | 0.038 | air | asphere |
| 10 | 21.4894 | 0.9356 | 1.55 / 56.1 | element 5, asphere |
| 11 | -3.0188 | 0.7038 | air | asphere |
| 12 | 1.4886 | 0.5923 | 1.54 / 55.9 | element 6, asphere |
| 13 | 1.0991 | 0.7247 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 48.4136 | 3.6648E-02 | -1.142E-02 | 2.4459E-03 | -3.6015E-04 | 3.4882E-05 | -1.9916E-06 | 5.0634E-08 |
| 2 | -0.9064 | 5.756E-02 | -4.3207E-03 | 2.9357E-03 | -1.1083E-02 | 8.3687E-03 | -2.7774E-03 | 3.3477E-04 |
| 3 | 1.5701 | -2.5488E-02 | 3.9815E-03 | -2.2218E-02 | 2.2837E-02 | -1.3766E-02 | 4.339E-03 | -5.1695E-04 |
| 4 | 78.3389 | -4.8753E-02 | 2.7327E-02 | 3.5053E-02 | -8.2758E-02 | 8.083E-02 | 4.4334E-02 | -5.0192E-02 |
| 6 | 1.6406 | -4.8903E-02 | 1.1787E-01 | -5.3847E-01 | 1.8671E+00 | -3.7221E+00 | 3.9164E+00 | -1.6643E+00 |
| 7 | -22.4277 | -1.7489E-01 | -1.3541E-01 | 6.85E-01 | -1.7048E+00 | 2.6892E+00 | -2.3072E+00 | 8.4095E-01 |
| 8 | -23.5058 | -2.691E-01 | -3.0374E-01 | 1.0561E+00 | -2.0244E+00 | 2.9032E+00 | -2.4448E+00 | 8.4417E-01 |
| 9 | -80 | 3.7238E-02 | -6.0207E-01 | 1.2622E+00 | -1.2869E+00 | 7.7502E-01 | -2.6672E-01 | 4.063E-02 |
| 10 | -80 | 1.0823E-01 | -5.6014E-01 | 1.0285E+00 | -1.0275E+00 | 5.9355E-01 | -1.8701E-01 | 2.4996E-02 |
| 11 | 1.5013 | -7.2099E-02 | 1.0239E-01 | -9.726E-02 | 5.8491E-02 | -2.0926E-02 | 3.7068E-03 | -1.6582E-04 |
| 12 | -5.8927 | -5.2145E-02 | -7.5267E-02 | 5.96E-02 | -2.8112E-02 | 7.6559E-03 | -1.0233E-03 | 5.1371E-05 |
| 13 | -2.1212 | -1.0884E-01 | 3.7677E-02 | -9.0734E-03 | 1.4607E-03 | -1.5076E-04 | 8.9319E-06 | -2.3499E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.29 | mm | 0.0412 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 65 deg | 3.4 | mm | 0.068 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.3 the focal length is 2.284 mm
  and the rays meet; with the printed ones it is 2.256 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
