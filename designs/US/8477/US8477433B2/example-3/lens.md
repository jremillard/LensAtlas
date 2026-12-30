# Miniature camera lens, 4 elements, 3.47 mm, f/2.5

- lens: US8477433B2/example-3
- source: US8477433B2
- example: Example 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.47
- f_number: 2.5
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical imaging lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 3.47 mm at f/2.5, with a
half field of 37.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.5 (focal length divided by entrance pupil diameter).
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 1.278830 | 0.48 | 1.530 / 55.8 | element 1, asphere |
| 3 | 16.401900 | 0.142 | air | asphere |
| 4 | -3.075700 | 0.186 | 1.633 / 23.4 | element 2, asphere |
| 5 | -13.430900 | 0.868 | air | asphere |
| 6 | -21.780000 | 0.62 | 1.633 / 23.4 | element 3, asphere |
| 7 | -1.809390 | 0.351 | air | asphere |
| 8 | -17.469300 | 0.35 | 1.583 / 30.2 | element 4, asphere |
| 9 | 1.353560 | 0.3 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 | filter or cover glass |
| 11 | infinity | 0.351 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.889986 | 6.682E-02 | -1.50813E-01 | 7.47063E-01 | -2.50799E+00 | 4.35472E+00 | -4.58714E+00 | 7.77784E-01 | 0 | 0 |
| 3 | 27.1721 | -6.91207E-02 | -4.29749E-01 | 9.78449E-01 | -2.67882E+00 | 3.56133E+00 | -3.05677E+00 | 8.71618E-01 | 0 | 0 |
| 4 | 5.95219 | 1.22407E-01 | -4.29586E-01 | 1.67205E+00 | -3.87223E+00 | 4.20243E+00 | -1.29177E+00 | -2.0898E-02 | 0 | 0 |
| 5 | -44.716 | 2.66263E-01 | -4.34722E-01 | 2.39647E+00 | -5.45076E+00 | 6.91108E+00 | -3.92069E+00 | 7.09841E-01 | 0 | 0 |
| 6 | -28.2286 | -1.11776E-01 | 3.08786E-01 | -5.49517E-01 | 5.3732E-01 | -3.14641E-01 | 1.08563E-01 | -2.08125E-02 | 0 | 0 |
| 7 | -0.306436 | -2.05304E-01 | 7.16269E-01 | -1.11958E+00 | 9.76389E-01 | -4.63666E-01 | 1.12038E-01 | -1.11329E-02 | 0 | 0 |
| 8 | 68.1834 | -8.37385E-01 | 1.79201E+00 | -2.74043E+00 | 2.67252E+00 | -1.63064E+00 | 6.25245E-01 | -1.46692E-01 | 1.91926E-02 | -1.0754E-03 |
| 9 | -23.6679 | 5.1402E-03 | -1.5236E-01 | 1.73464E-01 | -1.10429E-01 | 4.41837E-02 | -1.12574E-02 | 1.76369E-03 | -1.54165E-04 | 5.68615E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.47 | mm | 0.0139 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
