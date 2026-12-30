# Miniature camera lens, 7 elements, 6.16 mm, f/1.84

- lens: US11543634B2/example-11
- source: US11543634B2
- example: Example 11, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.16
- f_number: 1.84
- half_field_deg: 24.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
group". It has 7 elements and 14 aspheric surfaces. The focal length is 6.16 mm at f/1.84, with a
half field of 24.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.8527 | air | 0 in the patent, stop |
| 2 | 1.8907 | 1.2441 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -11.1023 | 0.03 | air | 2 in the patent, asphere |
| 4 | 46.2405 | 0.24 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.4038 | 0.0378 | air | 4 in the patent, asphere |
| 6 | 1.94 | 0.2779 | 1.65 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 2.4477 | 0.2707 | air | 6 in the patent, asphere |
| 8 | 4.8809 | 0.24 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 2.7846 | 0.6169 | air | 8 in the patent, asphere |
| 10 | -12.3605 | 0.3842 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | -6.7096 | 0.6426 | air | 10 in the patent, asphere |
| 12 | 5.7916 | 0.2443 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | 5.7042 | 0.4331 | air | 12 in the patent, asphere |
| 14 | -6.145 | 0.4848 | 1.54 / 55.9 | 13 in the patent, element 7, asphere |
| 15 | 10.2243 | 0.3937 | air | 14 in the patent, asphere |
| 16 | infinity | 0.11 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.2998 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0031 | -2.7104E-03 | -1.6288E-03 | 2.0147E-03 | -3.6564E-03 | 3.5234E-03 | -2.1821E-03 | 8.1359E-04 |
| 3 | -2.3936 | -2.3004E-02 | 4.4819E-02 | -4.9746E-02 | 5.0849E-02 | -4.1033E-02 | 2.2597E-02 | -7.8077E-03 |
| 4 | 78.3911 | -3.8776E-02 | 5.1425E-02 | -7.1224E-02 | 9.6213E-02 | -9.0026E-02 | 5.3869E-02 | -1.9811E-02 |
| 5 | 0.029 | -1.5709E-01 | 1.2999E-01 | -2.6166E-01 | 4.982E-01 | -5.9601E-01 | 4.3629E-01 | -1.9022E-01 |
| 6 | -0.028 | -1.644E-01 | 9.6414E-02 | -2.1594E-01 | 5.2197E-01 | -6.8113E-01 | 4.8351E-01 | -1.7873E-01 |
| 7 | -0.5997 | -2.3664E-03 | -1.6051E-03 | -8.9747E-04 | 2.9875E-01 | -6.3581E-01 | 7.2336E-01 | -5.3844E-01 |
| 8 | 0.0102 | -2.0806E-02 | 2.4457E-02 | 1.6704E-01 | -3.8729E-01 | 7.1856E-01 | -9.2375E-01 | 7.1567E-01 |
| 9 | 0.0671 | -4.0325E-02 | 7.9785E-02 | -1.4749E-01 | 5.996E-01 | -1.4124E+00 | 2.0088E+00 | -1.7219E+00 |
| 10 | 91.3506 | -9.179E-02 | -5.3999E-02 | 2.3507E-01 | -8.6856E-01 | 1.9334E+00 | -2.6994E+00 | 2.2953E+00 |
| 11 | 10.599 | -8.9736E-02 | 1.0166E-02 | -1.8234E-02 | -2.4138E-02 | 1.2888E-01 | -2.0468E-01 | 1.6432E-01 |
| 12 | -96.5907 | -1.0069E-01 | -4.9788E-03 | 5.1962E-02 | -1.9725E-01 | 2.4454E-01 | -1.4879E-01 | 4.9206E-02 |
| 13 | -83.3649 | -1.5489E-01 | 1.7999E-01 | -2.2039E-01 | 1.3069E-01 | -3.4465E-02 | 1.136E-03 | 1.5032E-03 |
| 14 | 2.8202 | -2.9664E-01 | 4.2416E-01 | -3.5915E-01 | 1.9541E-01 | -6.977E-02 | 1.643E-02 | -2.4814E-03 |
| 15 | 9.0599 | -2.8648E-01 | 3.1338E-01 | -2.5277E-01 | 1.4368E-01 | -5.66E-02 | 1.4884E-02 | -2.4728E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.7105E-04 | 1.5265E-05 |
| 3 | 1.5217E-03 | -1.2746E-04 |
| 4 | 4.0935E-03 | -3.66E-04 |
| 5 | 4.5248E-02 | -4.524E-03 |
| 6 | 2.8054E-02 | -5.3862E-04 |
| 7 | 2.5768E-01 | -5.7288E-02 |
| 8 | -2.9383E-01 | 4.901E-02 |
| 9 | 8.193E-01 | -1.6355E-01 |
| 10 | -1.0978E+00 | 2.2674E-01 |
| 11 | -6.8934E-02 | 1.2145E-02 |
| 12 | -8.472E-03 | 5.944E-04 |
| 13 | -3.3312E-04 | 2.29E-05 |
| 14 | 2.1979E-04 | -8.7366E-06 |
| 15 | 2.3371E-04 | -9.5323E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.16 | mm | 0.142 | printed | Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 1.8 %
  short (6.046 instead of 6.16 mm). With the usual indices of these plastics, 1.546 for 1.55 and
  1.666 for 1.67, it is 6.146 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 6.046 mm and the patent prints 6.16. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
