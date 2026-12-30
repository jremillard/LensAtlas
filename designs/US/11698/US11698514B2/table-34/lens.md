# Miniature camera lens, 6 elements, 5.99 mm, f/2.19

- lens: US11698514B2/table-34
- source: US11698514B2
- example: Table 34, TABLE-US-00034 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.99
- f_number: 2.19
- half_field_deg: 22.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Imaging lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 5.99 mm at f/2.19, with a half field
of 22.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2.19 (focal length divided by entrance pupil diameter).
- Half field: 22.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5288 | 1.1513 | 1.55 / 56.1 | element 1, asphere |
| 2 | -12.4629 | 0.1168 | air | asphere |
| 3 | -9.4432 | 0.24 | 1.67 / 19.4 | element 2, asphere |
| 4 | 3.9110 | 0.6014 | air | asphere |
| 5 | -5.8547 | 0.2722 | 1.67 / 20.4 | element 3, asphere |
| 6 | -2.7606 | 0.0595 | air | asphere |
| 7 | -6.2739 | 0.24 | 1.55 / 56.1 | element 4, asphere |
| 8 | 4.2450 | 0.5872 | air | asphere |
| 9 | -12.3015 | 0.2543 | 1.55 / 56.1 | element 5, asphere |
| 10 | 21.3961 | 0.5087 | air | asphere |
| 11 | -15.0000 | 0.6489 | 1.64 / 23.5 | element 6, asphere |
| 12 | -30.0000 | 0.0839 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.5658 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.3082 | 9.0951E-03 | -4.8627E-03 | 1.7754E-02 | -1.5114E-02 | -2.5591E-03 | 1.778E-02 | -1.5586E-02 | 6.0877E-03 | -9.633E-04 |
| 2 | 25.1341 | -7.0716E-03 | 1.0583E-01 | -2.3205E-01 | 4.0605E-01 | -5.5361E-01 | 5.1433E-01 | -2.9824E-01 | 9.6277E-02 | -1.3097E-02 |
| 3 | -41.1914 | -9.6634E-02 | 2.7966E-01 | -3.8094E-01 | 2.7388E-01 | -2.6603E-02 | -1.2996E-01 | 1.1137E-01 | -3.8224E-02 | 4.8673E-03 |
| 4 | -70.0369 | 3.4869E-02 | -4.9186E-02 | 2.7493E-01 | -7.4506E-01 | 1.0515E+00 | -8.0331E-01 | 2.6651E-01 | 1.6944E-02 | -2.509E-02 |
| 5 | -13.2925 | -8.0088E-02 | -2.6988E-01 | 2.8107E+00 | -1.5345E+01 | 4.7635E+01 | -9.1845E+01 | 1.067E+02 | -6.8263E+01 | 1.8479E+01 |
| 6 | -76.5665 | -4.9221E-01 | 2.4561E+00 | -8.5809E+00 | 2.218E+01 | -4.0713E+01 | 5.0116E+01 | -3.9687E+01 | 1.8445E+01 | -3.8248E+00 |
| 7 | -46.3318 | -3.8076E-01 | 1.298E+00 | -3.0546E+00 | 4.3203E+00 | 1.2977E-01 | -1.1559E+01 | 1.8404E+01 | -1.2569E+01 | 3.3417E+00 |
| 8 | -17.1824 | -2.8241E-01 | 7.9702E-01 | -2.3622E+00 | 6.2472E+00 | -1.1322E+01 | 1.3535E+01 | -1.0221E+01 | 4.3841E+00 | -8.0849E-01 |
| 9 | 0 | -5.1761E-03 | -2.6465E-02 | 6.3961E-02 | -1.3165E-01 | 1.887E-01 | -1.4749E-01 | 6.2204E-02 | -1.342E-02 | 1.1634E-03 |
| 10 | 0 | 2.9744E-04 | 1.1438E-02 | -3.8968E-02 | 5.3091E-02 | -4.703E-02 | 2.8812E-02 | -1.1289E-02 | 2.451E-03 | -2.2044E-04 |
| 11 | -17.6124 | -4.3995E-02 | 1.6919E-02 | 1.6514E-02 | -2.1615E-02 | 1.091E-02 | -3.0131E-03 | 4.7492E-04 | -4.0032E-05 | 1.4004E-06 |
| 12 | 0 | -7.334E-02 | 3.7179E-02 | -2.6803E-02 | 1.9146E-02 | -9.9453E-03 | 3.2732E-03 | -6.5117E-04 | 7.1675E-05 | -3.3075E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.99 | mm | 0.218 | printed | TABLE-US-00034 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.545 for 1.55 / 56.1,
  1.639 for 1.64 / 23.5, 1.671 for 1.67 / 19.4, 1.667 for 1.67 / 20.4 the focal length is 5.957 mm
  and the rays meet; with the printed ones it is 5.787 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
