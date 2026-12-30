# Miniature camera lens, 6 elements, 5.75 mm

- lens: US10983306B2/example-2
- source: US10983306B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.75
- f_number: not given
- half_field_deg: 24.53
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 6 elements and 12 aspheric surfaces. The focal length is 5.75 mm, with a half field
of 24.53 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.11675 behind surface 6, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 24.53 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6895 | 0.544 | 1.544 / 56 | element 1, asphere |
| 2 | 4.4223 | 0.03 | air | asphere |
| 3 | 3.2222 | 0.7712 | 1.544 / 56 | element 2, asphere |
| 4 | 265.4716 | 0.276 | air | asphere |
| 5 | -7.334 | 0.23 | 1.661 / 20.4 | element 3, asphere |
| 6 | 3.4564 | 0.2335 | air | asphere |
| 7 | infinity | 0.14 | air | stop |
| 8 | -8.2603 | 0.2301 | 1.671 / 40.99 | element 4, asphere |
| 9 | -6.4413 | 0.8882 | air | asphere |
| 10 | 14.7984 | 0.25 | 1.544 / 56 | element 5, asphere |
| 11 | 2.0302 | 0.154 | air | asphere |
| 12 | 11.7001 | 0.862 | 1.65 / 21.5 | element 6, asphere |
| 13 | -11.0395 | 0.1 | air | asphere |
| 14 | infinity | 0.21 | 1.519 / 64.2 | |
| 15 | infinity | 0.5061 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.0096 | -0.0120 | -0.0028 | -0.0056 | 0.0108 | -0.0055 | 0.0006 | 0 |
| 2 | 6.8208 | -0.0703 | 0.1647 | -0.1039 | 0.0558 | -0.0262 | 0.0049 | 0 |
| 3 | 1.6967 | -0.0587 | 0.1710 | -0.0867 | 0.0212 | -0.0038 | 0 | 0 |
| 4 | -1.0000 | -0.0230 | 0.0367 | -0.0304 | 0.0110 | -0.0021 | 0 | 0 |
| 5 | -1.0000 | 0.0370 | 0.1078 | -0.1449 | 0.0991 | -0.0183 | 0 | 0 |
| 6 | 4.5330 | 0.0330 | 0.0988 | 0.0315 | -0.2377 | 0.3026 | 0 | 0 |
| 8 | 0 | -0.1704 | 0.0230 | -0.0312 | 0.1046 | -0.1353 | 0 | 0 |
| 9 | 0 | -0.0880 | 0.0581 | -0.0092 | 0.0517 | -0.0419 | 0 | 0 |
| 10 | 0 | -0.1870 | 0.0217 | 0.1272 | -0.1279 | 0.0583 | -0.0133 | 0.0012 |
| 11 | 0 | -0.2425 | 0.1625 | -0.0975 | 0.0387 | -0.0101 | 0.0016 | -0.0001 |
| 12 | 0 | -0.0679 | 0.0965 | -0.0924 | 0.0438 | -0.0108 | 0.0014 | -0.0001 |
| 13 | -1.0000 | -0.0814 | 0.0427 | -0.0157 | 0.0009 | 0.0009 | -0.0002 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.75 | mm | 0.023 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
