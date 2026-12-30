# Miniature camera lens, 6 elements, 3.9 mm, f/2.8

- lens: US8310767B2/example-1
- source: US8310767B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 2.8
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largen Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.9 mm at f/2.8, with a
half field of 36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.569510 | 0.531 | 1.544 / 55.9 | element 1, asphere |
| 2 | -14.798900 | -0.001 | air | asphere |
| 3 | infinity | 0.079 | air | stop |
| 4 | -8.250700 | 0.252 | 1.634 / 23.8 | element 2, asphere |
| 5 | 9.195600 | 0.451 | air | asphere |
| 6 | -7.194000 | 0.25 | 1.634 / 23.8 | element 3, asphere |
| 7 | 36.964500 | 0.118 | air | asphere |
| 8 | -3.053300 | 0.323 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.995240 | 0.1 | air | asphere |
| 10 | -2.947600 | 0.808 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.743310 | 0.102 | air | asphere |
| 12 | -6.328700 | 0.552 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.012740 | 0.7 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.539 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -7.25388 | 2.22876E-01 | -2.18793E-01 | 1.7717E-01 | -1.56149E-01 | 2.9398E-02 | -2.07519E-02 |
| 2 | 10.0379 | -2.80306E-02 | 2.138E-02 | -2.32063E-01 | 4.93699E-01 | -5.65306E-01 | 3.20589E-01 |
| 4 | 4.10838 | 2.14826E-02 | 2.3926E-02 | 2.32111E-01 | -8.19442E-01 | 1.42245E+00 | -6.99006E-01 |
| 5 | -100 | 9.711E-03 | 2.63865E-03 | 1.33729E-01 | -3.74732E-01 | 4.58355E-01 | -1.14126E-01 |
| 6 | -1 | -3.33382E-01 | -2.28386E-01 | 2.902E-01 | -4.58529E-01 | 3.49471E-01 | 0 |
| 7 | 16.9023 | -1.79614E-01 | -8.27328E-02 | 1.38007E-01 | -5.09041E-02 | 2.27092E-02 | 0 |
| 8 | 5.27736 | 5.06869E-02 | 7.91172E-02 | -2.18315E-01 | 2.9215E-01 | -1.71641E-01 | 3.72514E-02 |
| 9 | -0.389183 | 2.34692E-03 | 1.71434E-03 | 2.87826E-05 | 8.30047E-05 | 0 | 0 |
| 10 | 0.337791 | -1.63988E-03 | -7.98558E-04 | 5.45696E-04 | 4.73182E-04 | 0 | 0 |
| 11 | -3.33275 | -1.70905E-01 | 1.62961E-01 | -1.35624E-01 | 7.00447E-02 | -1.43196E-02 | 5.60388E-04 |
| 12 | -91.3443 | -2.49446E-02 | -2.71157E-02 | 1.23984E-02 | -9.71335E-04 | -1.60987E-04 | 1.9518E-05 |
| 13 | -8.31687 | -6.28862E-02 | 1.94811E-02 | -7.30192E-03 | 1.68238E-03 | -2.14675E-04 | 1.18682E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.0156 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
