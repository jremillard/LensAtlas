# Miniature camera lens, 4 elements, 4.229 mm, f/2.19

- lens: US10921557B2/table-5
- source: US10921557B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.229
- f_number: 2.19
- half_field_deg: 23.985
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system
of camera lens assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 4.229 mm
at f/2.19, with a half field of 23.985 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 300 from surface 1.
- Stop: 0.4456 behind surface 1, as printed in the patent.
- F-number 2.19 (focal length divided by entrance pupil diameter).
- Half field: 23.985 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2265 | 0.5836 | 1.537 / 56.11 | element 1, asphere |
| 2 | 2.7454 | 0.466 | air | asphere |
| 3 | 1.9709 | 0.3395 | 1.537 / 56.11 | element 2, asphere |
| 4 | 2.1446 | 0.4078 | air | asphere |
| 5 | -6.1834 | 0.23 | 1.622 / 23.53 | element 3, asphere |
| 6 | 32.0136 | 0.8055 | air | asphere |
| 7 | 10.0805 | 0.3073 | 1.537 / 56.11 | element 4, asphere |
| 8 | 2.5960 | 0.1831 | air | asphere |
| 9 | infinity | 0.21 | 1.517 / 64.17 | filter or cover glass |
| 10 | infinity | 0.4471 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2797 | 6.5522E-03 | -1.5398E-02 | 1.2197E-01 | -3.4843E-01 | 5.3559E-01 | -4.2031E-01 | 1.3626E-01 |
| 2 | 0.7034 | -6.04E-03 | 6.7426E-02 | -2.7188E-01 | 6.7107E-01 | -8.6524E-01 | 5.4634E-01 | -1.0163E-01 |
| 3 | 0.1197 | 5.6533E-03 | -3.7809E-02 | 3.3792E-01 | -2.9566E-01 | -1.0947E-01 | 6.3365E-01 | -4.5668E-02 |
| 4 | -1.5737 | -3.7367E-02 | 6.6576E-02 | -2.9776E-01 | 4.7819E-01 | 3.4924E-01 | -1.5035E+00 | 1.1364E+00 |
| 5 | 0.8045 | -4.7684E-01 | -3.9853E-01 | 8.2541E-01 | -3.682E+00 | 5.4735E+00 | -5.6836E+00 | 1.9258E+00 |
| 6 | -99 | -3.2187E-01 | 1.4697E-01 | -3.2673E-01 | 6.9018E-01 | -6.7204E-01 | 5.2623E-01 | -1.5823E-01 |
| 7 | -89.9476 | -4.1196E-01 | 4.8668E-01 | -5.0309E-01 | 3.3139E-01 | -1.3026E-01 | 2.9911E-02 | -3.0396E-03 |
| 8 | -30.661 | -2.7445E-01 | 2.5169E-01 | -2.1836E-01 | 1.1398E-01 | -3.4204E-02 | 4.7202E-03 | -1.3689E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.229 | mm | 0.0169 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.985 deg | 1.965 | mm | 0.0098 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Table 4 prints the F-number 2.19, the half field 23.985 degrees and an image height of 1.965 mm.
