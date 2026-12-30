# Miniature camera lens, 5 elements, 2.48 mm, f/2.23

- lens: US11733484B2/table-3
- source: US11733484B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.48
- f_number: 2.23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly and electronic device". It has 5 elements and 8 aspheric surfaces. The focal length is 2.48
mm at f/2.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 500 from surface 1.
- Stop: surface 3.
- F-number 2.23 (focal length divided by entrance pupil diameter).
- Field: image heights up to 2.28.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | 1.52 / 64.2 | element 1 |
| 2 | infinity | 0.4 | air |  |
| 3 | infinity | -0.106 | air | stop |
| 4 | 1.2903 | 0.4114 | 1.55 / 56.1 | element 2, asphere |
| 5 | 7.2395 | 0.3117 | air | asphere |
| 6 | -7.1800 | 0.2752 | 1.67 / 20.4 | element 3, asphere |
| 7 | 6.8552 | 0.1714 | air | asphere |
| 8 | -4.3742 | 0.7176 | 1.55 / 56.1 | element 4, asphere |
| 9 | -0.6255 | 0.0824 | air | asphere |
| 10 | 1.5554 | 0.2744 | 1.55 / 56.1 | element 5, asphere |
| 11 | 0.4794 | 0.3908 | air | asphere |
| 12 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 13 | infinity | 0.4701 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -13.4317 | 7.3471E-01 | -2.8013E+00 | 1.3088E+01 | -8.7236E+01 | 5.9526E+02 | -3.0559E+03 | 9.7684E+03 | -1.7111E+04 | 1.2473E+04 |
| 5 | 1.071 | -2.4227E-01 | 4.5343E-01 | -1.3386E+01 | 1.2801E+02 | -7.8872E+02 | 2.9922E+03 | -6.8004E+03 | 8.4737E+03 | -4.4446E+03 |
| 6 | 93.3851 | -5.6986E-01 | 8.3882E-01 | -1.0233E+01 | 5.4022E+01 | -1.417E+02 | 5.8494E+00 | 9.5567E+02 | -2.0633E+03 | 1.3796E+03 |
| 7 | -99 | -3.5896E-01 | 1.1241E+00 | -7.0311E+00 | 3.1642E+01 | -9.3449E+01 | 1.8079E+02 | -2.1684E+02 | 1.5014E+02 | -4.6697E+01 |
| 8 | -15.2741 | -6.913E-02 | 5.0136E-01 | -2.7685E+00 | 1.0797E+01 | -2.5124E+01 | 3.5138E+01 | -2.9302E+01 | 1.3454E+01 | -2.6145E+00 |
| 9 | -1.1731 | 8.7083E-01 | -2.9139E+00 | 8.0966E+00 | -1.7211E+01 | 2.6623E+01 | -2.682E+01 | 1.6287E+01 | -5.4056E+00 | 7.5411E-01 |
| 10 | -37.8762 | -2.3938E-01 | -1.746E-02 | 3.235E-01 | -3.5761E-01 | 2.177E-01 | -8.347E-02 | 1.9838E-02 | -2.65E-03 | 1.52E-04 |
| 11 | -4.2677 | -2.9596E-01 | 3.3368E-01 | -3.1027E-01 | 2.1794E-01 | -1.0908E-01 | 3.6864E-02 | -7.86E-03 | 9.44E-04 | -4.8E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.48 | mm | 0.0323 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 2.48 mm and the rays meet; with the printed ones it is
  2.454 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10, 17, 18.
- The patent prints A20 of surface 7 as +4.6697E+01. This is a misprint, -4.6697E+01 is used here:
  with the printed sign rays at 60 to 80 percent of the field miss each other by 70 to 290
  micrometers, with the other one by less than 4.
