# Miniature camera lens, 6 elements, 4.57 mm, f/1.92

- lens: US11573402B2/table-20
- source: US11573402B2
- example: Table 20, TABLE-US-00020 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.57
- f_number: 1.92
- half_field_deg: 41.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.57 mm at f/1.92, with a
half field of 41.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.496 behind surface 1, as printed in the patent.
- F-number 1.92 (focal length divided by entrance pupil diameter).
- Half field: 41.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6637 | 0.7309 | 1.55 / 56.1 | element 1, asphere |
| 2 | 6.7498 | 0.1087 | air | asphere |
| 3 | 12.2803 | 0.232 | 1.67 / 20.4 | element 2, asphere |
| 4 | 4.1400 | 0.3146 | air | asphere |
| 5 | 18.3563 | 0.4768 | 1.55 / 56.1 | element 3, asphere |
| 6 | 32.7180 | 0.154 | air | asphere |
| 7 | 12.3721 | 0.26 | 1.67 / 20.4 | element 4, asphere |
| 8 | 13.4802 | 0.3889 | air | asphere |
| 9 | -72.5486 | 0.4993 | 1.55 / 56.1 | element 5, asphere |
| 10 | -2.3172 | 0.6155 | air | asphere |
| 11 | -5.5388 | 0.4657 | 1.54 / 55.9 | element 6, asphere |
| 12 | 1.9340 | 0.5658 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.2199 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -6.2636 | 1.6988E-01 | -1.2319E-01 | 1.4146E-01 | -1.5883E-01 | 1.6685E-01 | -1.3665E-01 | 7.1983E-02 | -2.0275E-02 | 2.0109E-03 |
| 2 | 0.7654 | -8.0556E-02 | 1.2528E-01 | -2.6226E-01 | 5.8063E-01 | -9.1209E-01 | 8.8779E-01 | -5.0677E-01 | 1.5382E-01 | -1.9106E-02 |
| 3 | 72.8264 | -1.39E-01 | 2.3263E-01 | -2.4502E-01 | 4.172E-01 | -8.0547E-01 | 1.0244E+00 | -7.419E-01 | 2.8143E-01 | -4.3645E-02 |
| 4 | 3.0799 | -9.5823E-02 | 3.0933E-01 | -7.7152E-01 | 2.091E+00 | -3.8467E+00 | 4.3071E+00 | -2.6895E+00 | 7.9272E-01 | -5.7494E-02 |
| 5 | 70.8384 | -1.0449E-01 | 1.6657E-01 | -8.2175E-01 | 2.5564E+00 | -5.152E+00 | 6.4792E+00 | -4.8824E+00 | 2E+00 | -3.3625E-01 |
| 6 | 0 | -1.6719E-01 | 1.8439E-01 | -3.2907E-01 | 2.9304E-01 | 3.4214E-02 | -4.556E-01 | 5.3406E-01 | -2.6851E-01 | 5.0828E-02 |
| 7 | 0 | -2.4925E-01 | 1.5197E-01 | -8.2762E-02 | -1.2565E-02 | 1.1502E-01 | -2.2461E-01 | 2.33E-01 | -1.146E-01 | 2.086E-02 |
| 8 | -25.3385 | -1.9238E-01 | 8.2614E-02 | -5.191E-02 | 9.8666E-02 | -1.6006E-01 | 1.4254E-01 | -6.7524E-02 | 1.6239E-02 | -1.5597E-03 |
| 9 | 0 | -1.4399E-02 | -1.1343E-01 | 2.0742E-01 | -2.8297E-01 | 2.4548E-01 | -1.3361E-01 | 4.3701E-02 | -7.7183E-03 | 5.6039E-04 |
| 10 | -1.3969 | 2.8764E-02 | -4.9831E-02 | 7.3889E-02 | -7.6005E-02 | 4.6159E-02 | -1.5911E-02 | 3.0821E-03 | -3.1345E-04 | 1.3022E-05 |
| 11 | -0.6648 | -2.7074E-01 | 2.393E-01 | -1.4162E-01 | 5.6856E-02 | -1.4629E-02 | 2.369E-03 | -2.3403E-04 | 1.2909E-05 | -3.0519E-07 |
| 12 | -17.578 | -9.9994E-02 | 5.2989E-02 | -1.8178E-02 | 3.4886E-03 | -2.7169E-04 | -2.4762E-05 | 7.3535E-06 | -6.0197E-07 | 1.7428E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.57 | mm | 0.0725 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.667 for 1.67 / 20.4 the focal length is 4.565 mm and the rays meet; with
  the printed ones it is 4.506 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
