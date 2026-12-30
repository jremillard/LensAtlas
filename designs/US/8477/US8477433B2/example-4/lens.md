# Miniature camera lens, 4 elements, 3.83 mm, f/3

- lens: US8477433B2/example-4
- source: US8477433B2
- example: Example 4, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.83
- f_number: 3
- half_field_deg: 34.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical imaging lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 3.83 mm at f/3, with a
half field of 34.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 3 (focal length divided by entrance pupil diameter).
- Half field: 34.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.095 | air | stop |
| 2 | 1.716090 | 0.693 | 1.514 / 56.8 | element 1, asphere |
| 3 | -5.647000 | 0.077 | air | asphere |
| 4 | -6.909700 | 0.25 | 1.614 / 25.6 | element 2, asphere |
| 5 | 5.660300 | 1.014 | air | asphere |
| 6 | 22.205100 | 0.958 | 1.530 / 55.8 | element 3, asphere |
| 7 | -1.331620 | 0.296 | air | asphere |
| 8 | -2.799840 | 0.294 | 1.514 / 56.8 | element 4, asphere |
| 9 | 1.471000 | 0.4 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 | filter or cover glass |
| 11 | infinity | 0.299 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -1.31887 | 5.27913E-02 | -2.59452E-01 | 1.17697E+00 | -2.83482E+00 | 3.55878E+00 | -2.46838E+00 | 6.96371E-01 | 0 | 0 |
| 3 | -76.3063 | 4.04736E-03 | -2.4475E-01 | 1.04745E+00 | -2.7891E+00 | 3.79706E+00 | -2.84004E+00 | 6.98691E-01 | 0 | 0 |
| 4 | 50.7128 | 1.4496E-01 | -5.16446E-01 | 1.72345E+00 | -3.51416E+00 | 3.97676E+00 | -2.60283E+00 | 8.74495E-01 | 0 | 0 |
| 5 | -2.87342 | 1.60686E-01 | -7.39861E-01 | 2.68256E+00 | -5.57592E+00 | 6.50857E+00 | -3.91695E+00 | 9.65771E-01 | 0 | 0 |
| 6 | 90 | -7.32394E-02 | 1.95516E-01 | -4.35508E-01 | 5.13482E-01 | -3.53033E-01 | 1.30791E-01 | -2.11861E-02 | 0 | 0 |
| 7 | -3.51112 | -2.77354E-01 | 7.42151E-01 | -1.12902E+00 | 9.58337E-01 | -4.57386E-01 | 1.14987E-01 | -1.17858E-02 | 0 | 0 |
| 8 | -2.71433 | -7.31824E-01 | 1.76336E+00 | -2.75621E+00 | 2.67601E+00 | -1.6299E+00 | 6.25357E-01 | -1.46667E-01 | 1.91975E-02 | -1.07478E-03 |
| 9 | -20.566 | 1.1437E-02 | -1.48132E-01 | 1.71865E-01 | -1.1051E-01 | 4.42576E-02 | -1.12521E-02 | 1.76018E-03 | -1.54342E-04 | 5.80638E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.83 | mm | 0.0153 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
