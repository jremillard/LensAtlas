# Miniature camera lens, 3 elements, 3.16 mm, f/2.8

- lens: US8537474B1/example-4
- source: US8537474B1
- example: Example 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.16
- f_number: 2.8
- half_field_deg: 28.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system". It has
3 elements and 6 aspheric surfaces. The focal length is 3.16 mm at f/2.8, with a half field of 28.9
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
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 28.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.105 | air | stop |
| 2 | 1.170 | 0.435 | 1.544 / 55.9 | element 1, asphere |
| 3 | 30.769 | 0.435 | air | asphere |
| 4 | -1.186 | 0.566 | 1.650 / 21.4 | element 2, asphere |
| 5 | -2.063 | 0.508 | air | asphere |
| 6 | 1.378 | 0.501 | 1.530 / 55.8 | element 3, asphere |
| 7 | 1.143 | 0.5 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 | filter or cover glass |
| 9 | infinity | 0.461 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.8517 | 9.6082E-02 | 6.2655E-02 | -1.131E+00 | 3.0852E+00 | -5.5378E+00 | 0 |
| 3 | -1 | -1.1647E-01 | -4.0598E-01 | 8.5929E-01 | -3.4641E+00 | 2.1337E+00 | 0 |
| 4 | -1.5418 | -1.9539E-01 | -5.9598E-02 | 2.2186E+00 | -1.0184E+01 | 1.6985E+01 | -9.8944E+00 |
| 5 | 0.77351 | -8.9776E-02 | 4.2295E-01 | 1.9645E-01 | -8.1994E-01 | 9.2953E-01 | -1.9445E-01 |
| 6 | -3.8058 | -3.9833E-01 | 2.8295E-01 | -1.0447E-01 | -8.3496E-03 | 1.0978E-02 | 1.7882E-04 |
| 7 | -4.2581 | -2.5586E-01 | 1.5345E-01 | -6.9775E-02 | 1.1522E-02 | 9.7546E-04 | -6.2546E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.16 | mm | 0.0126 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
