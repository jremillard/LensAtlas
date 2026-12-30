# Miniature camera lens, 7 elements, 1.09 mm, f/2.07

- lens: US11092787B2/table-10
- source: US11092787B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.09
- f_number: 2.07
- half_field_deg: 97.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and
electronic apparatus having the same". It has 7 elements and 10 aspheric surfaces. The focal length
is 1.09 mm at f/2.07, with a half field of 97.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.07 (focal length divided by entrance pupil diameter).
- Half field: 97.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.987 | 1 | 1.77250 / 49.6 | element 1 |
| 2 | 2.745 | 1.64 | air |  |
| 3 | 1970.282 | 0.84 | 1.54410 / 56.1 | element 2, asphere |
| 4 | 1.859 | 0.99 | air | asphere |
| 5 | 6.418 | 1.1 | 2.00100 / 29.1 | element 3 |
| 6 | -7.980 | 0.88 | air |  |
| 7 | infinity | 0.03 | air | stop |
| 8 | 2.479 | 0.76 | 1.54410 / 56.1 | element 4, asphere |
| 9 | -1.578 | 0.1 | air | asphere |
| 10 | -1.578 | 0.4 | 1.65100 / 21.5 | element 5, asphere |
| 11 | 10.246 | 0.05 | air | asphere |
| 12 | 2.719 | 0.71 | 1.54410 / 56.1 | element 6, asphere |
| 13 | -4.618 | 0.21 | air | asphere |
| 14 | 1.282 | 0.45 | 1.54410 / 56.1 | element 7, asphere |
| 15 | 1.175 | 0.59 | air | asphere |
| 16 | infinity | 0.11 | 1.51680 / 64.2 | filter or cover glass |
| 17 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -50 | 2.951347E-02 | -1.150135E-02 | 2.018463E-03 | -2.032016E-04 | 1.139266E-05 | -2.69184E-07 |
| 4 | -0.624728 | 5.825933E-02 | -1.636682E-02 | -3.673477E-03 | 2.602661E-03 | -4.671832E-04 | 2.723445E-05 |
| 8 | -5.460625 | -2.05685E-02 | -2.167706E-01 | 3.952621E-01 | -1.152133E+00 | 0 | 0 |
| 9 | 1.951794 | -1.509679E-01 | 2.884533E-01 | -4.918149E-01 | 2.467846E-01 | 0 | 0 |
| 10 | -1.938834 | -1.201487E-01 | 4.36295E-01 | -8.544863E-01 | 6.146768E-01 | 0 | 0 |
| 11 | 93.482383 | 2.465543E-02 | 8.21935E-02 | -1.545382E-01 | 1.365558E-01 | -5.494896E-02 | 0 |
| 12 | -3.835578 | 6.593856E-03 | -7.332548E-02 | 7.567048E-02 | -2.738198E-02 | 3.327372E-03 | 0 |
| 13 | -49.920797 | -1.838192E-01 | 2.592131E-01 | -2.727883E-01 | 1.677758E-01 | -3.620044E-02 | 0 |
| 14 | -5.625431 | -9.847732E-02 | -7.758803E-02 | 9.545902E-03 | 4.784047E-02 | -2.191998E-02 | 2.61623E-03 |
| 15 | -1.663361 | -1.611846E-01 | -7.322209E-03 | 4.392431E-02 | -2.326896E-02 | 5.893865E-03 | -6.331018E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.09 | mm | 0.00967 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
