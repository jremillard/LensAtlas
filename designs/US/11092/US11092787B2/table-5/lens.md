# Miniature camera lens, 8 elements, 0.97 mm, f/2.27

- lens: US11092787B2/table-5
- source: US11092787B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.97
- f_number: 2.27
- half_field_deg: 97.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and
electronic apparatus having the same". It has 8 elements and 10 aspheric surfaces. The focal length
is 0.97 mm at f/2.27, with a half field of 97.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number 2.27 (focal length divided by entrance pupil diameter).
- Half field: 97.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.00000 | 2.25 | 1.516798 / 64.1983 | element 1 |
| 2 | 15.00000 | 2.25 | air |  |
| 3 | 13.99800 | 0.7 | 1.729160 / 54.6735 | element 2 |
| 4 | 2.70000 | 1.229441 | air |  |
| 5 | 2.17522 | 1 | 1.544100 / 56.0928 | element 3, asphere |
| 6 | 0.78702 | 2.050149 | air | asphere |
| 7 | 3.25400 | 1.314802 | 1.834805 / 42.7218 | element 4 |
| 8 | -11.68800 | 0.979771 | air |  |
| 9 | 2.19808 | 0.990153 | 1.544100 / 56.0928 | element 5, asphere |
| 10 | -1.28587 | 0.05 | air | asphere |
| 11 | -1.33455 | 0.4 | 1.651000 / 21.4851 | element 6, asphere |
| 12 | 3.29870 | 0.05 | air | asphere |
| 13 | 1.65488 | 0.559187 | 1.544100 / 56.0928 | element 7, asphere |
| 14 | 2.51666 | 0.069343 | air | asphere |
| 15 | 1.48798 | 0.56267 | 1.544100 / 56.0928 | element 8, asphere |
| 16 | 6.81283 | 0.534485 | air | asphere |
| 17 | infinity | 0.11 | 1.516798 / 64.1983 | filter or cover glass |
| 18 | infinity | 0.346522 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.634411 | -2.57754E-02 | -7.77871E-04 | 1.75457E-04 | -9.26417E-06 |
| 6 | -0.924619 | -2.69641E-02 | -2.13976E-02 | 4.26637E-03 | -2.38733E-04 |
| 9 | -0.775575 | -3.10551E-02 | -8.70697E-02 | 1.67071E-01 | -4.62873E-01 |
| 10 | 0.467503 | -2.29528E-02 | 8.09821E-03 | -4.21672E-02 | 2.12893E-02 |
| 11 | -0.692448 | -7.16165E-03 | 6.01662E-02 | -2.86401E-01 | 2.38064E-01 |
| 12 | -44.532811 | 2.41567E-02 | 4.99825E-02 | -2.88871E-02 | 2.57081E-03 |
| 13 | -6.659309 | -1.48317E-02 | 1.7324E-02 | 5.02579E-03 | -6.02897E-03 |
| 14 | -4.701856 | -7.92013E-02 | 2.51214E-02 | 2.73354E-03 | -2.91183E-03 |
| 15 | -5.872608 | -2.8168E-02 | -2.49801E-03 | -2.79954E-03 | -1.50945E-03 |
| 16 | 6.74014 | 4.87719E-03 | -1.19432E-02 | -2.70418E-03 | 6.95682E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.97 | mm | 0.0066 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19.
