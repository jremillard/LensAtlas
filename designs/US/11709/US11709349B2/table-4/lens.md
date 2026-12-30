# Miniature camera lens, 6 elements, 5.99 mm

- lens: US11709349B2/table-4
- source: US11709349B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.99
- half_field_deg: 24.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 5.99 mm, with a half
field of 24.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5726 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 24.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5521 | 0.9171 | 1.55 / 56.1 | element 1, asphere |
| 2 | -9.2046 | 0.05 | air | asphere |
| 3 | 92.8171 | 0.2287 | 1.67 / 20.4 | element 2, asphere |
| 4 | 3.4734 | 0.3192 | air | asphere |
| 5 | 11.3211 | 0.2456 | 1.55 / 56.1 | element 3, asphere |
| 6 | 4.3856 | 0.4576 | air | asphere |
| 7 | -11.4784 | 0.3608 | 1.65 / 23.5 | element 4, asphere |
| 8 | -4.4038 | 0.1092 | air | asphere |
| 9 | -2.2473 | 0.2 | 1.55 / 56.1 | element 5, asphere |
| 10 | -7.9696 | 0.9666 | air | asphere |
| 11 | -3.5901 | 0.7552 | 1.55 / 56.1 | element 6, asphere |
| 12 | -7.7945 | 0.2735 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.4165 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0509 | -9.19E-03 | 4.555E-03 | -4.29E-02 | 1.0885E-01 | -1.8016E-01 | 1.849E-01 | -1.1529E-01 | 3.9512E-02 | -5.68E-03 |
| 2 | 1.5572 | 4.8469E-02 | -6.746E-02 | 8.4566E-02 | 1.3737E-01 | -6.6071E-01 | 1.0128E+00 | -8.0084E-01 | 3.3167E-01 | -5.726E-02 |
| 3 | 99 | 5.3242E-02 | -4.764E-02 | -2.8E-04 | 6.2066E-01 | -1.9816E+00 | 2.9363E+00 | -2.3869E+00 | 1.0403E+00 | -1.9229E-01 |
| 4 | 5.156 | 2.9198E-02 | 1.1306E-01 | -7.3877E-01 | 3.5116E+00 | -9.37E+00 | 1.4816E+01 | -1.4024E+01 | 7.3973E+00 | -1.6871E+00 |
| 5 | 4.386 | 9.2101E-02 | -7.423E-02 | 9.41E-01 | -4.0718E+00 | 1.1694E+01 | -2.1313E+01 | 2.372E+01 | -1.4623E+01 | 3.8514E+00 |
| 6 | -3.2414 | 4.4875E-02 | -1.5691E-01 | 1.458E+00 | -7.6674E+00 | 2.5977E+01 | -5.5209E+01 | 7.1191E+01 | -5.0833E+01 | 1.551E+01 |
| 7 | -75.2453 | -1.6322E-01 | -4.1522E-01 | 1.8788E+00 | -8.9533E+00 | 2.6315E+01 | -5.0536E+01 | 6.0769E+01 | -4.2190E+01 | 1.3002E+01 |
| 8 | 8.1685 | -1.1062E-01 | -3.2477E-01 | 1.3244E+00 | -4.5917E+00 | 1.0255E+01 | -1.4096E+01 | 1.1601E+01 | -5.2997E+00 | 1.0527E+00 |
| 9 | 3.263 | 5.739E-02 | -1.3901E-01 | 7.0088E-01 | -2.2748E+00 | 4.7617E+00 | -5.9745E+00 | 4.3081E+00 | -1.6439E+00 | 2.5712E-01 |
| 10 | -93.3431 | 5.2428E-02 | 3.3294E-02 | -6.576E-02 | 4.9124E-02 | -4.959E-02 | 4.383E-02 | -2.229E-02 | 5.795E-03 | -6.1E-04 |
| 11 | -21.6676 | -7.848E-02 | 3.5531E-02 | -5.2E-03 | -9.7E-06 | 1.66E-04 | -5.7E-05 | 1.23E-05 | -1.5E-06 | 7.52E-08 |
| 12 | -12.1386 | -4.707E-02 | -3.49E-03 | 5.918E-03 | -1.76E-03 | 1.02E-04 | 4.76E-05 | -1.4E-05 | 2.09E-06 | -1.2E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.99 | mm | 0.098 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 5.992 mm and the rays meet; with the printed ones it is
  5.901 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
- The patent prints A18 of surface 7 as -1.2190E+01. This is a misprint, -4.2190E+01 is used here:
  the value that makes the rays off the axis meet is -42.2, the first digit was misread. With the
  printed one some of them miss by 800 micrometers, with this one by less than 1.
