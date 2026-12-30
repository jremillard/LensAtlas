# Miniature camera lens, 3 elements, 3.22 mm, f/2.4

- lens: US8537474B1/example-2
- source: US8537474B1
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.22
- f_number: 2.4
- half_field_deg: 28.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system". It has
3 elements and 6 aspheric surfaces. The focal length is 3.22 mm at f/2.4, with a half field of 28.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 28.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.501 | 0.555 | 1.544 / 55.9 | element 1, asphere |
| 2 | -10.979 | -0.031 | air | asphere |
| 3 | infinity | 0.478 | air | stop |
| 4 | -1.299 | 0.616 | 1.640 / 23.3 | element 2, asphere |
| 5 | -2.020 | 0.517 | air | asphere |
| 6 | 1.456 | 0.527 | 1.535 / 56.3 | element 3, asphere |
| 7 | 1.225 | 0.5 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 9 | infinity | 0.446 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.18825 | -3.4158E-02 | -1.5469E-01 | 2.3163E-01 | -4.8206E-01 | 0 | 0 |
| 2 | -6.9293 | -1.454E-01 | 4.6512E-02 | -5.469E-01 | 5.2039E-01 | 0 | 0 |
| 4 | -0.29444 | 2.0076E-03 | -1.4032E-05 | 1.1989E+00 | -2.9166E+00 | 2.7713E+00 | -5.3313E-01 |
| 5 | -11.502 | -2.0331E-01 | 4.956E-01 | -2.8929E-01 | 1.2067E-01 | 1.3781E-01 | -1.1198E-01 |
| 6 | -4.1874 | -2.0499E-01 | 1.3488E-01 | -6.0105E-02 | 1.3269E-02 | 1.4625E-03 | -7.7268E-04 |
| 7 | -3.6626 | -1.4311E-01 | 6.0169E-02 | -1.5442E-02 | -2.7435E-03 | 2.017E-03 | -2.3704E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.22 | mm | 0.0129 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
