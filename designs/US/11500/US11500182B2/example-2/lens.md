# Wide-angle lens, 5 elements, 1.76 mm, f/2.26

- lens: US11500182B2/example-2
- source: US11500182B2
- example: Example 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.76
- f_number: 2.26
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system".
It has 5 elements and 10 aspheric surfaces. The focal length is 1.76 mm at f/2.26, with a half field
of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.26 (focal length divided by entrance pupil diameter).
- Half field: 60 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.1928 | 0.3358 | 1.661 / 20.353 | element 1, asphere |
| 2 | 1.0894 | 0.5433 | air | asphere |
| 3 | 5.4370 | 0.5946 | 1.544 / 56.113 | element 2, asphere |
| 4 | -2.1687 | 0.1469 | air | asphere |
| 5 | 1.9620 | 0.23 | 1.661 / 20.353 | element 3, asphere |
| 6 | 1.7246 | 0.095 | air | asphere |
| 7 | 13.1390 | 0.96 | 1.544 / 56.113 | element 4, asphere |
| 8 | -0.7166 | 0.03 | air | asphere |
| 9 | 1.3223 | 0.3539 | 1.661 / 20.353 | element 5, asphere |
| 10 | 0.5544 | 0.362 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.197 | filter or cover glass |
| 12 | infinity | 0.6372 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.98276E-01 | 1.1249E-02 | -2.15004E-01 | 4.60664E-01 | -3.63833E-01 | 8.4883E-02 | 0 |
| 2 | 0 | 4.55134E-01 | 9.3926E-02 | 1.868629E+00 | -1.0560375E+01 | 3.7640371E+01 | -4.5802151E+01 | 0 |
| 3 | -96.80463 | -1.07547E-01 | 6.92716E-01 | -1.5616812E+01 | 1.03040539E+02 | -3.58854999E+02 | 4.77321032E+02 | 0 |
| 4 | 4.42124 | -7.39839E-01 | 1.762464E+00 | -7.792844E+00 | 2.3000245E+01 | -4.0355988E+01 | 2.6791611E+01 | 0 |
| 5 | 0 | -9.53608E-01 | 1.311834E+00 | -4.049826E+00 | 1.044048E+01 | -1.4946486E+01 | 8.525191E+00 | 0 |
| 6 | -4.50605 | -2.93012E-01 | -1.09564E-01 | 7.30042E-01 | -9.13554E-01 | 3.16668E-01 | 2.9463E-02 | 0 |
| 7 | 99 | 2.55193E-01 | -6.36615E-01 | 1.097542E+00 | -1.127725E+00 | 6.32429E-01 | -1.54086E-01 | 0 |
| 8 | -0.77609 | 6.65143E-01 | -1.325737E+00 | 2.282118E+00 | -2.416037E+00 | 1.503664E+00 | -3.90997E-01 | 0 |
| 9 | 0 | -7.35327E-01 | 5.94517E-01 | -9.18076E-01 | 1.20121E+00 | -1.031307E+00 | 4.79508E-01 | -9.1447E-02 |
| 10 | -3.66851 | -2.73636E-01 | 2.04665E-01 | -1.11688E-01 | 3.9079E-02 | -8.461E-03 | 1.002E-03 | -4.9E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.76 | mm | 0.00704 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Stop: the patent says that the stop is between the first and the second lens and prints no
  distance. It is taken at the first surface of the second lens.
