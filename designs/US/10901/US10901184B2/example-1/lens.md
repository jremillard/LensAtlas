# Miniature camera lens, 6 elements, 5.18 mm, f/2.46

- lens: US10901184B2/example-1
- source: US10901184B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.18
- f_number: 2.46
- half_field_deg: 26.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 6 elements and 12 aspheric surfaces. The focal length is 5.18 mm at f/2.46, with a
half field of 26.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2.46 (focal length divided by entrance pupil diameter).
- Half field: 26.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4245 | 0.6949 | 1.546 / 56.114 | element 1, asphere |
| 2 | 21.3719 | 0.1453 | air | asphere |
| 3 | -13.8981 | 0.23 | 1.667 / 20.353 | element 2, asphere |
| 4 | 5.9870 | 0.2005 | air | asphere |
| 5 | 5.5554 | 0.23 | 1.644 / 23.517 | element 3, asphere |
| 6 | 2.8779 | 0.5528 | air | asphere |
| 7 | 11.3944 | 0.4277 | 1.644 / 23.517 | element 4, asphere |
| 8 | -15.5182 | 0.6339 | air | asphere |
| 9 | -4.2835 | 0.35 | 1.546 / 56.114 | element 5, asphere |
| 10 | -4.1370 | 0.1728 | air | asphere |
| 11 | 11.8502 | 0.4 | 1.536 / 55.650 | element 6, asphere |
| 12 | 2.3063 | 0.6 | air | asphere |
| 13 | infinity | 0.21 | 1.518 / 64.197 | filter or cover glass |
| 14 | infinity | 0.2572 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.805255 | 3.394E-02 | 4.2357E-02 | -1.86735E-01 | 5.67629E-01 | -9.48738E-01 | 8.93679E-01 | -4.38975E-01 | 8.5225E-02 | 0 |
| 2 | 0.231516 | 7.941E-03 | 3.2732E-02 | -1.25043E-01 | 2.64877E-01 | -3.09931E-01 | 1.70829E-01 | -4.1433E-02 | 3.343E-03 | 0 |
| 3 | 0.749858 | 2.9587E-02 | 1.11283E-01 | 1.30731E-01 | -1.143529E+00 | 2.962423E+00 | -3.982922E+00 | 2.690128E+00 | -7.12788E-01 | 0 |
| 4 | 10 | -1.03542E-01 | 4.62557E-01 | -3.34346E-01 | -5.47535E-01 | 2.817662E+00 | -4.267172E+00 | 2.569727E+00 | -3.42539E-01 | 0 |
| 5 | 0 | -4.65097E-01 | 8.41756E-01 | -6.6678E-01 | 4.33373E-01 | -4.84927E-01 | 3.93581E-01 | -1.51385E-01 | 2.1696E-02 | 0 |
| 6 | 0 | -3.51097E-01 | 6.95337E-01 | -5.10106E-01 | 1.81153E-01 | -2.5525E-02 | -2.657E-03 | 1.262E-03 | -1.07E-04 | 0 |
| 7 | -0.327507 | -1.37905E-01 | 3.9918E-02 | 1.4958E-02 | 8.0229E-02 | -1.26227E-01 | 7.8374E-02 | -2.416E-02 | 2.975E-03 | 0 |
| 8 | 0.931643 | -1.20785E-01 | 6.434E-03 | 4.5598E-02 | -2.6466E-02 | 2.8323E-02 | -2.1504E-02 | 6.683E-03 | -7.13E-04 | 0 |
| 9 | -7.873515 | -1.9598E-02 | -2.58912E-01 | 3.19186E-01 | -2.63217E-01 | 1.92072E-01 | -9.8427E-02 | 2.6932E-02 | -2.873E-03 | 0 |
| 10 | 0.090826 | 4.4283E-02 | -1.94897E-01 | 2.04235E-01 | -9.6895E-02 | 2.4332E-02 | -3.354E-03 | 2.4E-04 | -7E-06 | 0 |
| 11 | 15.991895 | -2.5142E-01 | 1.59818E-01 | -4.9111E-02 | 8.928E-03 | -1.02E-03 | 7.1E-05 | -3E-06 | 0 | 0 |
| 12 | -0.277581 | -3.09234E-01 | 2.41318E-01 | -1.61637E-01 | 7.9981E-02 | -2.7632E-02 | 6.376E-03 | -9.22E-04 | 7.5E-05 | -3E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.18 | mm | 0.0207 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
