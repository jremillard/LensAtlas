# Miniature camera lens, 6 elements, 1.26 mm, f/2.2

- lens: US10901185B2/table-7
- source: US10901185B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.26
- f_number: 2.2
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging
system". It has 6 elements and 10 aspheric surfaces. The focal length is 1.26 mm at f/2.2, with a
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
| 2 | 1.0400 | 0.7208 | air |  |
| 3 | -7.1223 | 1 | 1.67 / 10.4 | element 2, asphere |
| 4 | -4.5599 | 0.1146 | air | asphere |
| 5 | infinity | 0.0626 | air | stop |
| 6 | 1.1436 | 0.5637 | 1.55 / 56.1 | element 3, asphere |
| 7 | -1.0213 | 0.03 | air | asphere |
| 8 | -2.5978 | 0.22 | 1.65 / 23.5 | element 4, asphere |
| 9 | 1.1487 | 0.0848 | air | asphere |
| 10 | 1.7720 | 0.4963 | 1.55 / 56.1 | element 5, asphere |
| 11 | -4.9549 | 0.419 | air | asphere |
| 12 | 1.0534 | 0.3811 | 1.54 / 55.9 | element 6, asphere |
| 13 | 0.8603 | 0.4767 | air | asphere |
| 14 | infinity | 0.1984 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.2065 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -20.327 | -1.6875E-01 | 1.9864E-01 | -1.8547E+00 | 9.8054E+00 | -3.0923E+01 | 6.033E+01 | -7.0627E+01 | 4.5378E+01 | -1.2246E+01 |
| 4 | 5.8699 | -3.4875E-01 | -7.299E-01 | 3.5333E+01 | -4.4785E+02 | 3.3986E+03 | -1.6136E+04 | 4.681E+04 | -7.5788E+04 | 5.2465E+04 |
| 6 | -2.3091 | -3.1828E-01 | 9.8056E-01 | -2.4878E+00 | -2.3513E+00 | 7.4021E+01 | -3.6995E+02 | 9.1548E+02 | -1.1362E+03 | 5.635E+02 |
| 7 | -1.7161 | 1.0116E+00 | -1.9995E+01 | 1.9396E+02 | -1.2041E+03 | 4.9992E+03 | -1.3741E+04 | 2.3903E+04 | -2.3746E+04 | 1.0248E+04 |
| 8 | 3.887 | 7.6091E-01 | -1.8941E+01 | 1.8101E+02 | -1.0648E+03 | 4.1911E+03 | -1.1009E+04 | 1.8414E+04 | -1.7649E+04 | 7.3508E+03 |
| 9 | -2.9641 | -3.9193E-01 | 2.9521E-01 | 6.6474E+00 | -3.436E+01 | 7.9671E+01 | -7.2315E+01 | -6.1182E+01 | 1.8764E+02 | -1.1668E+02 |
| 10 | -6.9726 | -6.1351E-01 | 3.9952E+00 | -2.4327E+01 | 1.2317E+02 | -4.4233E+02 | 1.0607E+03 | -1.5878E+03 | 1.332E+03 | -4.7782E+02 |
| 11 | 30.7648 | -7.0551E-01 | 1.941E+00 | -2.513E+00 | -8.3553E+00 | 6.1465E+01 | -1.6908E+02 | 2.4926E+02 | -1.8898E+02 | 5.7177E+01 |
| 12 | -8.7518 | -2.0519E-01 | -1.6878E+00 | 6.6116E+00 | -1.4638E+01 | 2.2279E+01 | -2.32E+01 | 1.5565E+01 | -5.955E+00 | 9.6594E-01 |
| 13 | -1.1426 | -7.614E-01 | 3.5263E-01 | 1.1257E+00 | -3.2315E+00 | 4.3315E+00 | -3.4662E+00 | 1.671E+00 | -4.4627E-01 | 5.0512E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.26 | mm | 0.0166 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5 the focal length is 1.264 mm and the rays meet; with
  the printed ones it is 1.249 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
