# Miniature camera lens, 6 elements, 5.99 mm

- lens: US11709349B2/table-16
- source: US11709349B2
- example: Table 16, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.99
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 5.99 mm, with a half
field of 5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5581 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 24 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5917 | 0.8769 | 1.55 / 56.1 | element 1, asphere |
| 2 | -7.5349 | 0.0602 | air | asphere |
| 3 | 42.8338 | 0.2347 | 1.67 / 20.4 | element 2, asphere |
| 4 | 3.2879 | 0.4738 | air | asphere |
| 5 | -8233.6400 | 0.2211 | 1.55 / 56.1 | element 3, asphere |
| 6 | 5.9057 | 0.5265 | air | asphere |
| 7 | -10.5677 | 0.3851 | 1.65 / 23.5 | element 4, asphere |
| 8 | -3.9706 | 0.0859 | air | asphere |
| 9 | -2.2971 | 0.2135 | 1.55 / 56.1 | element 5, asphere |
| 10 | -9.5515 | 0.9187 | air | asphere |
| 11 | -4.5310 | 0.666 | 1.55 / 56.1 | element 6, asphere |
| 12 | -11.1047 | 0.2473 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.3904 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0639 | -7.7E-03 | -9.58E-03 | 2.8678E-02 | -9.576E-02 | 1.7397E-01 | -1.9212E-01 | 1.2608E-01 | -4.556E-02 | 7.036E-03 |
| 2 | 0.3743 | 4.0455E-02 | -3.606E-02 | 1.0279E-01 | -2.3377E-01 | 3.3994E-01 | -3.23E-01 | 1.9861E-01 | -7.192E-02 | 1.1763E-02 |
| 3 | 99 | 4.0155E-02 | -1.52E-03 | 9.7545E-02 | -2.5378E-01 | 3.1457E-01 | -2.2352E-01 | 9.135E-02 | -2.013E-02 | 2.086E-03 |
| 4 | 5.6781 | 2.1174E-02 | 5.9349E-02 | -5.075E-02 | 3.1394E-01 | -1.0549E+00 | 1.8166E+00 | -1.7202E+00 | 8.3235E-01 | -1.6061E-01 |
| 5 | 99 | 7.115E-02 | 4.9807E-02 | 4.794E-01 | -2.4123E+00 | 6.9462E+00 | -1.2143E+01 | 1.2838E+01 | -7.5256E+00 | 1.8915E+00 |
| 6 | -11.2589 | 5.688E-03 | 1.2453E-01 | -4.2552E-01 | 2.0016E+00 | -6.279E+00 | 1.2319E+01 | -1.4485E+01 | 9.4024E+00 | -2.5714E+00 |
| 7 | -0.8629 | -1.9832E-01 | -2.6411E-01 | 1.0513E+00 | -5.122E+00 | 1.421E+01 | -2.4484E+01 | 2.4832E+01 | -1.394E+01 | 3.4444E+00 |
| 8 | 9.3647 | -1.2047E-01 | -2.5243E-01 | 6.7951E-01 | -1.4647E+00 | 3.4407E+00 | -6.4162E+00 | 6.9511E+00 | -3.8626E+00 | 8.6453E-01 |
| 9 | 3.1699 | 4.4408E-02 | -2.3052E-01 | 5.9168E-01 | -2.3376E-01 | -4.8646E-01 | -1.566E-01 | 1.3423E+00 | -1.137E+00 | 2.9682E-01 |
| 10 | 1.6385 | 5.4511E-02 | -7.728E-02 | 2.7472E-01 | -5.0208E-01 | 4.8414E-01 | -2.7238E-01 | 9.0173E-02 | -1.631E-02 | 1.242E-03 |
| 11 | -28.0626 | -6.951E-02 | 2.574E-02 | -1.78E-03 | -1.35E-03 | 8.7E-04 | -3.2E-04 | 6.52E-05 | -7E-06 | 3E-07 |
| 12 | 13.6441 | -5.961E-02 | 5.316E-03 | 1.421E-03 | -3.7E-04 | -5.3E-04 | 3.58E-04 | -1E-04 | 1.44E-05 | -8.1E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.99 | mm | 0.0999 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 5.992 mm and the rays meet; with the printed ones it is
  5.9 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
