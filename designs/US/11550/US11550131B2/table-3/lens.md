# Miniature camera lens, 6 elements, 3.69 mm

- lens: US11550131B2/table-3
- source: US11550131B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.69
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Imaging apparatus and
electronic device". It has 6 elements and 12 aspheric surfaces. The focal length is 3.69 mm, with a
half field of 38.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 89.5933 from surface 1.
- Stop: 0.4067 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4204 | 0.6563 | 1.55 / 56.1 | element 1, asphere |
| 2 | 5.9837 | 0.1012 | air | asphere |
| 3 | 6.0890 | 0.2119 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.9261 | 0.3113 | air | asphere |
| 5 | 11.1261 | 0.3301 | 1.55 / 56.1 | element 3, asphere |
| 6 | -25.8507 | 0.1396 | air | asphere |
| 7 | -4.3407 | 0.2791 | 1.67 / 24.0 | element 4, asphere |
| 8 | -14.3793 | 0.3114 | air | asphere |
| 9 | 2.5963 | 0.5443 | 1.64 / 24.0 | element 5, asphere |
| 10 | 6.2140 | 0.4032 | air | asphere |
| 11 | 2.6241 | 0.4369 | 1.55 / 56.1 | element 6, asphere |
| 12 | 1.2744 | 0.1978 | air | asphere |
| 13 | infinity | 0.099 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.5499 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.3008 | 6.5076E-02 | 5.067E-03 | -5.468E-02 | 1.9492E-01 | -3.8111E-01 | 4.4196E-01 | -3.0495E-01 | 1.1456E-01 | -1.85E-02 |
| 2 | 1.6816 | -8.281E-02 | 7.4241E-02 | -4.531E-02 | 1.783E-02 | -3.57E-02 | 4.5341E-02 | -2.797E-02 | 8.732E-03 | -1.38E-03 |
| 3 | -47.2537 | -1.3672E-01 | 2.0491E-01 | -2.4731E-01 | 7.8221E-01 | -2.0563E+00 | 3.1791E+00 | -2.829E+00 | 1.3637E+00 | -2.763E-01 |
| 4 | -4.8908 | -7.619E-02 | 1.8578E-01 | -2.6488E-01 | 8.6557E-01 | -1.9526E+00 | 2.333E+00 | -1.0576E+00 | -2.9578E-01 | 3.3817E-01 |
| 5 | 81.6701 | -8.159E-02 | 3.04E-02 | -2.2969E-01 | 2.2588E-01 | 6.6169E-01 | -2.9644E+00 | 4.7868E+00 | -3.6859E+00 | 1.1378E+00 |
| 6 | 99 | -1.013E-01 | 3.1071E-02 | 1.5381E-01 | -9.9495E-01 | 2.2048E+00 | -2.7463E+00 | 2.0979E+00 | -9.3762E-01 | 1.8865E-01 |
| 7 | 13.9814 | -1.8237E-01 | 1.4064E-01 | 3.9962E-01 | -1.5443E+00 | 2.691E+00 | -2.5531E+00 | 1.3252E+00 | -3.4799E-01 | 3.4787E-02 |
| 8 | -35.1105 | -2.1915E-01 | 1.4836E-01 | 1.3032E-01 | -5.0147E-01 | 7.4706E-01 | -6.0236E-01 | 2.693E-01 | -6.312E-02 | 6.079E-03 |
| 9 | 0 | -7.629E-02 | -2.169E-02 | 4.064E-02 | -4.344E-02 | 2.9737E-02 | -1.27E-02 | 3.253E-03 | -4.5E-04 | 2.6E-05 |
| 10 | 2.1719 | -5.81E-03 | -1.864E-02 | -4.61E-03 | 1.0965E-02 | -6.76E-03 | 2.306E-03 | -4.6E-04 | 5.15E-05 | -2.4E-06 |
| 11 | -0.3167 | -2.8921E-01 | 1.6327E-01 | -7.609E-02 | 2.6833E-02 | -6.39E-03 | 9.9E-04 | -9.6E-05 | 5.36E-06 | -1.3E-07 |
| 12 | -5.5559 | -1.3912E-01 | 8.0051E-02 | -3.716E-02 | 1.202E-02 | -2.56E-03 | 3.53E-04 | -3.1E-05 | 1.53E-06 | -3.3E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.69 | mm | 0.0395 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 3.7 mm and the rays meet; with the printed ones it is
  3.657 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
- The object is at the printed distance 90, a close one (counted from the stop, 0.4067 behind the
  vertex of surface 1). The image height is 3.33.
