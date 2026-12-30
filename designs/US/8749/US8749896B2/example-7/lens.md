# Miniature camera lens, 6 elements, 4.493 mm, f/2.22

- lens: US8749896B2/example-7
- source: US8749896B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.493
- f_number: 2.22
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus
provided with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
4.493 mm at f/2.22, with a half field of 37.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.22 (focal length divided by entrance pupil diameter).
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.099 | air | stop |
| 2 | 1.8715 | 0.742 | 1.53391 / 55.89 | element 1, asphere |
| 3 | 5.6301 | 0.206 | air | asphere |
| 4 | 7.0098 | 0.35 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.4863 | 0.113 | air | asphere |
| 6 | 3.8459 | 0.567 | 1.53391 / 55.89 | element 3, asphere |
| 7 | -10.1985 | 0.473 | air | asphere |
| 8 | -2.8531 | 0.513 | 1.53391 / 55.89 | element 4, asphere |
| 9 | -1.9567 | 0.1 | air | asphere |
| 10 | 4.6126 | 0.485 | 1.63351 / 23.63 | element 5, asphere |
| 11 | 2.9198 | 0.377 | air | asphere |
| 12 | 4.1246 | 0.659 | 1.53391 / 55.89 | element 6, asphere |
| 13 | 1.6973 | 0.7 | air | asphere |
| 14 | infinity | 0.11 | 1.51633 / 64.14 | filter or cover glass |
| 15 | infinity | 0.116 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.1930358 | -2.15222E-02 | 1.129006E-01 | -2.587966E-01 | 3.415639E-01 | -2.2251E-01 | 6.055529E-02 | 4.957782E-04 | 1.319846E-03 |
| 3 | 11.8323 | 2.021445E-03 | -6.635221E-02 | 7.194713E-02 | -1.063805E-01 | 1.305516E-01 | -9.381796E-02 | 5.644889E-02 | -3.424089E-02 |
| 4 | 16.19284 | 1.158388E-02 | -3.138786E-01 | 7.139515E-01 | -1.600715E+00 | 2.118413E+00 | -1.405571E+00 | 3.807638E-01 | -3.019831E-02 |
| 5 | -40.61409 | 6.546649E-02 | -1.772491E-01 | 9.468038E-01 | -2.56355E+00 | 3.347628E+00 | -2.167692E+00 | 6.16619E-01 | -4.403511E-02 |
| 6 | 0.089288 | -6.637701E-03 | -1.069055E-02 | -7.805679E-02 | 1.979668E-01 | -2.581639E-01 | 1.752749E-01 | -3.985024E-02 | -1.268772E-03 |
| 7 | 35.92794 | -1.117274E-01 | 7.223332E-01 | -2.344307E+00 | 4.477967E+00 | -5.307426E+00 | 3.874489E+00 | -1.645073E+00 | 3.220765E-01 |
| 8 | 0.559081 | 4.362452E-02 | 2.176404E-02 | 1.249439E-01 | -3.624065E-01 | 3.887047E-01 | -1.985989E-01 | 3.441174E-02 | 1.367139E-03 |
| 9 | -17.92527 | 3.767878E-02 | -1.729306E-01 | -7.378213E-03 | 3.126428E-01 | -4.012355E-01 | 2.577081E-01 | -8.296832E-02 | 1.004771E-02 |
| 10 | -0.1360019 | 3.614714E-02 | -1.403008E-01 | 1.687145E-02 | 2.926884E-02 | -1.490104E-02 | -1.821825E-03 | 2.114654E-03 | -2.657447E-05 |
| 11 | -42.95532 | -1.095485E-02 | -3.726687E-02 | -1.2227E-02 | 3.224105E-03 | 2.185727E-03 | 1.375439E-04 | -4.334456E-05 | -1.949607E-05 |
| 12 | -2.685485 | 8.474411E-03 | -3.802511E-01 | 2.097975E-01 | 1.021217E-03 | -2.830821E-02 | 1.058191E-02 | -2.181499E-03 | 2.130987E-04 |
| 13 | -6.579507 | 4.597701E-02 | -2.292901E-01 | 1.730937E-01 | -4.972236E-02 | -1.068775E-03 | 4.728265E-03 | -1.355649E-03 | 1.383361E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.493 | mm | 0.018 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
