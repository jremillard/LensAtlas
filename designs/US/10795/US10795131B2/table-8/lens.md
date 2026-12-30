# Miniature camera lens, 5 elements, 3.75 mm, f/1.8

- lens: US10795131B2/table-8
- source: US10795131B2
- example: Table 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.75
- f_number: 1.8
- half_field_deg: 40.54
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Communication Technologies (Changzhou) Co., Ltd. from the patent
"Camera optical lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.75 mm at
f/1.8, with a half field of 40.54 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.420 behind surface 1, as printed in the patent.
- F-number 1.8 (focal length divided by the printed entrance pupil diameter of 2.08 mm).
- Half field: 40.54 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.366 | 0.638 | 1.5441 / 56.12 | element 1, asphere |
| 2 | 5.183 | 0.087 | air | asphere |
| 3 | 220.788 | 0.224 | 1.6614 / 20.41 | element 2, asphere |
| 4 | 6.813 | 0.422 | air | asphere |
| 5 | -6.738 | 0.286 | 2.0240 / 20.41 | element 3, asphere |
| 6 | -8.752 | 0.37 | air | asphere |
| 7 | -6.432 | 0.665 | 1.5441 / 56.12 | element 4, asphere |
| 8 | -1.068 | 0.352 | air | asphere |
| 9 | -2.853 | 0.338 | 1.5352 / 56.12 | element 5, asphere |
| 10 | 1.683 | 0.353 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 12 | infinity | 0.528 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.02297 | -9.8718E-03 | 6.5064E-02 | -2.0841E-01 | 3.8724E-01 | -4.5321E-01 | 3.049E-01 | -1.0067E-01 |
| 2 | -61.879 | 6.0322E-03 | -1.9755E-01 | 7.0272E-01 | -1.512E+00 | 1.9265E+00 | -1.3248E+00 | 3.6439E-01 |
| 3 | 18.996 | -3.4303E-02 | 1.0728E-01 | 1.8382E-02 | -8.4741E-02 | 6.3852E-02 | 1.4444E-02 | -2.2343E-02 |
| 4 | 37.971 | -3.6353E-02 | 7.6911E-01 | -3.5927E+00 | 1.1116E+01 | -1.9657E+01 | 1.8608E+01 | -7.3383E+00 |
| 5 | 57.697 | -1.7015E-01 | 3.2679E-01 | -1.887E+00 | 6.2662E+00 | -1.1788E+01 | 1.1774E+01 | -4.838E+00 |
| 6 | 0.60398 | -1.2621E-01 | -2.1807E-02 | 1.7842E-01 | -4.2604E-01 | 4.8579E-01 | -2.4098E-01 | 3.5833E-02 |
| 7 | -8.151 | -5.5297E-02 | 6.9098E-02 | -8.6865E-02 | 6.9872E-02 | -2.7921E-02 | 5.2749E-03 | -3.7854E-04 |
| 8 | -1.0005 | 1.8187E-01 | -1.4753E-01 | 1.1314E-01 | -4.9372E-02 | 1.2516E-02 | -1.7693E-03 | 1.0783E-04 |
| 9 | -14.639 | -6.6916E-02 | 2.251E-02 | -3.102E-03 | 3.9483E-04 | -6.756E-05 | 7.6755E-06 | -3.3879E-07 |
| 10 | -12.593 | -6.3511E-02 | 2.5643E-02 | -8.973E-03 | 1.9995E-03 | -2.7737E-04 | 2.1599E-05 | -6.8485E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.75 | mm | 0.015 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.54 deg | 3.261 | mm | 0.0652 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
