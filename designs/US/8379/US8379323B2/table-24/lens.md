# Miniature camera lens, 6 elements, 4.04 mm, f/2.6

- lens: US8379323B2/table-24
- source: US8379323B2
- example: Example 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.04
- f_number: 2.6
- half_field_deg: 34.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.04 mm at f/2.6, with a
half field of 34.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.6 (focal length divided by entrance pupil diameter).
- Half field: 34.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.105 | air | stop |
| 2 | 2.716580 | 0.415 | 1.544 / 55.9 | element 1, asphere |
| 3 | -5.859900 | 0.097 | air | asphere |
| 4 | -81.300800 | 0.234 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.599200 | 0.541 | air | asphere |
| 6 | -10.592200 | 0.422 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.992570 | 0.154 | air | asphere |
| 8 | -1.274750 | 0.896 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.689280 | 0.2 | air | asphere |
| 10 | 3.018800 | 0.585 | 1.544 / 55.9 | element 5, asphere |
| 11 | 19.025900 | 0.905 | air | asphere |
| 12 | -1.614800 | 0.35 | 1.634 / 23.8 | element 6, asphere |
| 13 | -8.103700 | 0.4 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.286 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.663733 | 2.51538E-02 | 2.12877E-04 | 2.99447E-02 | -1.58989E-02 | -3.5797E-02 | -2.35137E-02 | 0 |
| 3 | -1 | 4.92106E-02 | 9.14506E-03 | 1.19571E-02 | -2.45779E-01 | 1.40465E-01 | -7.8584E-02 | 0 |
| 4 | -10 | -9.24554E-02 | 1.77181E-01 | -2.4997E-01 | 1.65944E-03 | -6.53869E-02 | 6.46504E-02 | 0 |
| 5 | -1 | -1.42742E-01 | 2.04054E-01 | -2.01879E-01 | 2.0255E-02 | 4.334E-02 | 3.14825E-03 | 0 |
| 6 | -10 | -1.89669E-01 | 1.05684E-01 | -1.76775E-01 | 1.75293E-01 | -6.80415E-02 | -7.67698E-03 | 0 |
| 7 | -0.717383 | -1.94107E-01 | 1.86597E-01 | -9.67008E-02 | 7.61765E-02 | -2.09978E-02 | -5.51006E-03 | 0 |
| 8 | -0.959763 | -3.39547E-02 | 1.21096E-01 | -1.0348E-02 | -2.4718E-02 | 1.27925E-02 | -3.29967E-03 | 0 |
| 9 | -0.0227883 | -1.73603E-02 | 2.03108E-02 | -7.11505E-03 | -1.17205E-04 | 5.76411E-04 | 0 | 0 |
| 10 | 1.43172 | -9.07539E-02 | -2.36163E-03 | 1.03063E-02 | -2.36965E-03 | -8.22315E-04 | 2.07017E-04 | 0 |
| 11 | -1 | -2.68059E-02 | -2.88723E-02 | 3.03849E-02 | -1.10453E-02 | 1.34201E-03 | -4.20761E-06 | 0 |
| 12 | -1.04522 | 6.62245E-02 | -3.39234E-02 | 8.0556E-03 | -9.52251E-04 | -1.45925E-05 | -9.57996E-06 | 4.78302E-06 |
| 13 | -1 | 4.8552E-02 | -2.2355E-02 | 2.90855E-03 | 7.7824E-05 | -3.02183E-05 | -1.92467E-06 | 3.45387E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.04 | mm | 0.0162 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Terms that a line break had cut in the text of the patent were added.
