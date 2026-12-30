# Miniature camera lens, 6 elements, 4.41 mm, f/2.2

- lens: US10345559B1/table-9
- source: US10345559B1
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.41
- f_number: 2.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.41 mm at f/2.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2 behind surface 1, as printed in the patent.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.928.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.860 | 0.449 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 5.218 | 0.047 | air | asphere |
| 3 | 4.723 | 0.2 | 1.6448 / 22.44 | element 2, asphere |
| 4 | 2.894 | 0.437 | air | asphere |
| 5 | 12.164 | 0.588 | 1.5439 / 55.95 | element 3, asphere |
| 6 | -4.294 | 0.251 | air | asphere |
| 7 | -4.783 | 0.312 | 2.1019 / 16.79 | element 4, asphere |
| 8 | -6.892 | 0.446 | air | asphere |
| 9 | 2.723 | 0.491 | 1.5352 / 56.12 | element 5, asphere |
| 10 | 13.843 | 0.961 | air | asphere |
| 11 | -1.471 | 0.317 | 1.7130 / 53.87 | element 6, asphere |
| 12 | -8.494 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.56676 | 7.3265E-04 | 1.4302E-03 | -3.7425E-02 | -1.0006E-02 | 5.5737E-03 | 2.8416E-02 | -2.5812E-02 |
| 2 | 1.8655 | -1.378E-01 | 1.0278E-01 | -3.8667E-02 | -3.6053E-02 | 1.1813E-02 | 8.7308E-03 | -1.0662E-02 |
| 3 | 12.969 | -1.5114E-01 | 1.8688E-01 | -5.2448E-02 | -2.6271E-02 | 6.8471E-03 | 1.1074E-02 | -1.4184E-02 |
| 4 | 5.2684 | -4.7137E-02 | 8.5577E-02 | -3.9857E-02 | 1.4682E-02 | -2.2695E-02 | 4.5087E-02 | -3.8539E-02 |
| 5 | 0 | -5.9415E-02 | -1.5571E-02 | -2.1109E-02 | -2.3232E-02 | 2.8473E-02 | -1.8894E-02 | 1.1267E-02 |
| 6 | -0.6842 | -7.3321E-02 | -3.6211E-02 | 5.8407E-03 | 5.0216E-03 | -1.365E-02 | 8.4684E-03 | -2.2383E-03 |
| 7 | -59.284 | -1.308E-01 | 7.7192E-02 | -1.1057E-02 | -8.268E-04 | 1.7882E-03 | -1.3724E-03 | 2.7624E-04 |
| 8 | -58.894 | -1.0981E-01 | 5.7043E-02 | -3.6394E-03 | -2.2449E-03 | -5.3448E-05 | 1.9101E-04 | -2.7756E-05 |
| 9 | -2.2259 | -6.3558E-02 | 1.2411E-03 | -1.1483E-03 | -1.3498E-03 | 6.5751E-04 | -1.6039E-04 | 4.0541E-06 |
| 10 | 0 | 2.8844E-02 | -3.1327E-02 | 8.9781E-03 | -1.5657E-03 | 1.7592E-04 | -1.5513E-05 | 1.0517E-06 |
| 11 | -1.2944 | 1.9674E-02 | -1.547E-02 | 5.9415E-03 | -9.7324E-04 | 9.1614E-05 | -4.2275E-06 | -2.8836E-08 |
| 12 | -7.5092 | 5.7114E-03 | -8.2361E-03 | 2.6975E-03 | -5.0566E-04 | 5.3023E-05 | -2.6844E-06 | 5.0159E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.41 | mm | 0.0176 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 15, 16.
