# Miniature camera lens, 4 elements, 2.13 mm, f/2.23

- lens: US11733484B2/table-1
- source: US11733484B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.13
- f_number: 2.23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly and electronic device". It has 4 elements and 6 aspheric surfaces. The focal length is 2.13
mm at f/2.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.23 (focal length divided by entrance pupil diameter).
- Field: image heights up to 1.95.
- Image: surface 10, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | 1.52 / 64.2 | element 1 |
| 2 | infinity | 0.3 | air |  |
| 3 | infinity | 0.03 | air | stop |
| 4 | 1.9396 | 0.5243 | 1.55 / 56.1 | element 2, asphere |
| 5 | -1.3624 | 0.3042 | air | asphere |
| 6 | -0.6885 | 0.3279 | 1.67 / 20.4 | element 3, asphere |
| 7 | -2.9544 | 0.1732 | air | asphere |
| 8 | 0.8262 | 1.0273 | 1.55 / 56.1 | element 4, asphere |
| 9 | 1.5324 | 0.677342 | air | asphere |
| 10 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -53.9994 | 6.6838E-01 | -1.0886E+01 | 1.7136E+02 | -2.4675E+03 | 2.3532E+04 | -1.4198E+05 | 5.1895E+05 | -1.0473E+06 | 8.9347E+05 |
| 5 | 2.322 | -3.5959E-01 | -1.5736E+00 | 2.9519E+01 | -3.2134E+02 | 2.2059E+03 | -9.3267E+03 | 2.3438E+04 | -3.2118E+04 | 1.8436E+04 |
| 6 | -0.0973 | -4.1583E-01 | 5.2837E+00 | 1.3346E+01 | -2.2945E+02 | 1.4945E+03 | -5.7365E+03 | 1.298E+04 | -1.5917E+04 | 8.1979E+03 |
| 7 | -99 | -2.651E+00 | 1.4559E+01 | -5.523E+01 | 1.6966E+02 | -3.4475E+02 | 3.9143E+02 | -1.4531E+02 | -1.3711E+02 | 1.1907E+02 |
| 8 | -9.7547 | -3.7519E-01 | -5.419E-02 | 3.5937E+00 | -1.2722E+01 | 2.3828E+01 | -2.7002E+01 | 1.8497E+01 | -7.0531E+00 | 1.1499E+00 |
| 9 | -2.2613 | -1.8435E-01 | -9.034E-02 | 4.6813E-01 | -6.5136E-01 | 5.1036E-01 | -2.4584E-01 | 7.1764E-02 | -1.164E-02 | 8.03E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.13 | mm | 0.0283 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.232 for the last distance. There the rays do not meet: they come together
  0.6773 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 2.134 mm and the rays meet; with the printed ones it is
  2.108 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8.
