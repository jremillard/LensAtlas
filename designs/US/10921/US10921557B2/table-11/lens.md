# Telephoto lens, 4 elements, 4.232 mm, f/2.19

- lens: US10921557B2/table-11
- source: US10921557B2
- example: Table 11, TABLE-US-00011 in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.232
- f_number: 2.19
- half_field_deg: 24.022
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system of
camera lens assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 4.232 mm at
f/2.19, with a half field of 24.022 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 260 from surface 1.
- Stop: surface 3.
- F-number 2.19 (focal length divided by entrance pupil diameter).
- Half field: 24.022 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3317 | 0.6214 | 1.537 / 56.11 | element 1, asphere |
| 2 | 4.3172 | 0.3788 | air | asphere |
| 3 | infinity | 0.2622 | air | stop |
| 4 | 2.3086 | 0.23 | 1.537 / 56.11 | element 2, asphere |
| 5 | 2.2785 | 0.4669 | air | asphere |
| 6 | -4.2961 | 0.23 | 1.622 / 23.53 | element 3, asphere |
| 7 | -9.2442 | 0.7684 | air | asphere |
| 8 | -2.0717 | 0.3222 | 1.537 / 56.11 | element 4, asphere |
| 9 | -10.6683 | 0.1052 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.17 | filter or cover glass |
| 11 | infinity | 0.3848 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.0576 | -1.2762E-02 | -2.1151E-02 | 1.6782E-02 | -2.4137E-02 | 7.1846E-03 | -1.5325E-03 | 0 |
| 2 | -28.3241 | 3.1977E-02 | -5.7865E-02 | 8.3184E-02 | -1.0469E-01 | 7.3509E-02 | -1.9755E-02 | 0 |
| 4 | 0.328 | -6.7136E-02 | -3.4551E-01 | 2.1253E+00 | -6.2494E+00 | 9.771E+00 | -6.2966E+00 | 0 |
| 5 | 0.3446 | -1.4229E-01 | -2.8744E-01 | 1.2418E+00 | -4.0581E+00 | 6.8061E+00 | -5.3201E+00 | 0 |
| 6 | 1 | -3.1293E-01 | -7.9039E-01 | 2.0954E+00 | -7.3127E+00 | 1.1542E+01 | -9.3772E+00 | 0 |
| 7 | -46.8962 | -1.2963E-01 | -2.3996E-01 | 4.894E-01 | -6.2835E-01 | 6.7012E-01 | -2.6628E-01 | 0 |
| 8 | -3.0032 | -8.7783E-02 | 1.0282E-01 | -3.9235E-02 | 7.8333E-03 | -8.4456E-04 | 4.5935E-05 | -9.86E-07 |
| 9 | -30.9666 | -1.2169E-01 | 6.2009E-02 | -2.3881E-02 | 4.2808E-03 | -3.9067E-04 | 1.822E-05 | -3.5013E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.232 | mm | 0.0169 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.022 deg | 1.965 | mm | 0.0518 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10.
