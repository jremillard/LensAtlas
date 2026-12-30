# Miniature camera lens, 6 elements, 6.7 mm

- lens: US11650398B2/table-4
- source: US11650398B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.7
- half_field_deg: 27.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Camera lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 6.7 mm, with a half field of 27.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 27.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.8543 | 0.3428 | 1.55 / 56.1 | element 1, asphere |
| 2 | 3.8913 | 0.12 | air | asphere |
| 3 | 2.2201 | 0.7937 | 1.55 / 56.1 | element 2, asphere |
| 4 | 12.6196 | 0.03 | air | asphere |
| 5 | 7.6061 | 0.342 | 1.67 / 20.4 | element 3, asphere |
| 6 | 2.9788 | 0.3449 | air | asphere |
| 7 | infinity | 0.5227 | air |  |
| 8 | 14.0915 | 0.2375 | 1.55 / 56.1 | element 4, asphere |
| 9 | 11.6474 | 0.875 | air | asphere |
| 10 | -9.0406 | 0.4869 | 1.67 / 20.4 | element 5, asphere |
| 11 | -4.3439 | 0.6724 | air | asphere |
| 12 | 11.1397 | 0.2472 | 1.55 / 56.1 | element 6, asphere |
| 13 | 2.4099 | 0.9712 | air | asphere |
| 14 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3137 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -9.7973E-03 | -6.0176E-03 | 9.8803E-03 | -1.4571E-02 | 1.8091E-02 | -1.406E-02 | 6.2932E-03 | -1.4873E-03 | 1.4263E-04 |
| 2 | 0 | 2.4857E-03 | -6.765E-02 | 1.6175E-01 | -2.2626E-01 | 2.0991E-01 | -1.2805E-01 | 4.906E-02 | -1.0641E-02 | 9.8863E-04 |
| 3 | -0.051 | 1.5216E-02 | -6.0378E-02 | 1.5343E-01 | -2.3347E-01 | 2.3319E-01 | -1.5356E-01 | 6.3198E-02 | -1.4532E-02 | 1.3957E-03 |
| 4 | -6.6189 | -3.6596E-02 | 4.4789E-02 | 2.0284E-03 | -7.9811E-02 | 9.2336E-02 | -4.4992E-02 | 8.5683E-03 | 1.4936E-04 | -1.7492E-04 |
| 5 | 23.1256 | -3.2348E-02 | 4.4209E-02 | 4.3794E-02 | -1.5582E-01 | 1.7305E-01 | -9.5257E-02 | 2.5966E-02 | -2.8021E-03 | 0 |
| 6 | 3.6283 | -5.8647E-03 | 6.0023E-02 | -1.8532E-01 | 6.0252E-01 | -1.2159E+00 | 1.5091E+00 | -1.1174E+00 | 4.5414E-01 | -7.8183E-02 |
| 8 | 19.9866 | -6.6061E-02 | -6.6236E-02 | 3.6699E-01 | -8.778E-01 | 1.3597E+00 | -1.3249E+00 | 7.925E-01 | -2.6678E-01 | 3.875E-02 |
| 9 | 65.5573 | -7.5979E-02 | -2.7305E-02 | 1.4744E-01 | -2.6442E-01 | 3.1171E-01 | -2.2666E-01 | 1.0137E-01 | -2.6167E-02 | 3.0495E-03 |
| 10 | 30.9467 | -2.94E-03 | -5.8343E-02 | 5.9146E-02 | -7.1276E-02 | 6.1994E-02 | -3.6713E-02 | 1.3052E-02 | -2.4216E-03 | 1.7904E-04 |
| 11 | 0 | 2.1716E-02 | -5.1564E-02 | 3.4639E-02 | -2.1115E-02 | 9.0454E-03 | -2.9089E-03 | 6.3324E-04 | -7.6382E-05 | 3.7418E-06 |
| 12 | 23.6006 | -1.9053E-01 | 9.4295E-02 | -3.3423E-02 | 8.8146E-03 | -2.1099E-03 | 3.9886E-04 | -4.6499E-05 | 2.8457E-06 | -6.985E-08 |
| 13 | -13.1688 | -1.2519E-01 | 6.0729E-02 | -2.0347E-02 | 4.4705E-03 | -6.5031E-04 | 5.9256E-05 | -3.1808E-06 | 9.1082E-08 | -1.0654E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.7 | mm | 0.0983 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 6.707 mm and the rays meet; with the printed ones it is
  6.611 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
