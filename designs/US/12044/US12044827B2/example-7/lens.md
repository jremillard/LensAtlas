# Miniature camera lens, 6 elements, 6.1 mm, f/2.04

- lens: US12044827B2/example-7
- source: US12044827B2
- example: Example 7, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.1
- f_number: 2.04
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 6.1 mm at f/2.04, with a
half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.6089 behind surface 1, as printed in the patent.
- F-number 2.04 (focal length divided by entrance pupil diameter).
- Half field: 23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9784 | 0.9415 | 1.55 / 56.1 | element 1, asphere |
| 2 | -66.6667 | 0.03 | air | asphere |
| 3 | 9.0153 | 0.33 | 1.68 / 19.2 | element 2, asphere |
| 4 | 10.2452 | 0.1271 | air | asphere |
| 5 | infinity | 0.0547 | air |  |
| 6 | -3.5987 | 0.3786 | 1.55 / 56.1 | element 3, asphere |
| 7 | -3.5016 | 0.218 | air | asphere |
| 8 | -15.0473 | 0.279 | 1.68 / 19.2 | element 4, asphere |
| 9 | 4.9628 | 0.9177 | air | asphere |
| 10 | -34.0954 | 0.3938 | 1.55 / 56.1 | element 5, asphere |
| 11 | 3.6697 | 0.2199 | air | asphere |
| 12 | 3.3385 | 0.7492 | 1.68 / 19.2 | element 6, asphere |
| 13 | 4.6874 | 0.4525 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.6845 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -3.966 | 5.8414E-02 | -2.3698E-02 | 2.4563E-02 | -1.9601E-02 | 6.2625E-03 | 3.5297E-03 | -4.1889E-03 | 1.5335E-03 | -2.0789E-04 |
| 2 | 42.8068 | -1.7231E-01 | 5.2407E-01 | -8.1647E-01 | 8.3686E-01 | -6.0736E-01 | 3.2371E-01 | -1.2191E-01 | 2.8161E-02 | -2.8924E-03 |
| 3 | -99 | -1.485E-01 | 3.844E-01 | -5.5106E-01 | 3.9755E-01 | -1.0243E-01 | -3.4856E-02 | 2.8058E-02 | -5.7211E-03 | 3.0897E-04 |
| 4 | -99 | 8.4835E-02 | -1.2288E-01 | 6.4147E-02 | -3.4399E-01 | 8.5332E-01 | -9.0164E-01 | 4.8415E-01 | -1.3148E-01 | 1.4431E-02 |
| 6 | -87.6238 | 2.3165E-01 | -5.374E-02 | -5.6825E-01 | 1.2128E+00 | -1.2501E+00 | 9.0563E-01 | -5.0549E-01 | 1.8306E-01 | -2.9515E-02 |
| 7 | -35.635 | 3.9119E-01 | -8.6681E-01 | 1.4203E+00 | -1.9709E+00 | 2.3369E+00 | -1.9954E+00 | 1.0941E+00 | -3.4634E-01 | 4.7256E-02 |
| 8 | 9.4202 | 2.449E-01 | -1.1014E+00 | 2.6859E+00 | -5.2481E+00 | 7.8148E+00 | -7.9545E+00 | 5.0962E+00 | -1.843E+00 | 2.8525E-01 |
| 9 | 18.8818 | 8.0591E-02 | -4.3461E-01 | 7.7621E-01 | -5.0079E-01 | -8.5534E-01 | 2.6611E+00 | -3.0896E+00 | 1.7561E+00 | -4.0236E-01 |
| 10 | -99 | -1.5024E-02 | -5.0672E-02 | -7.5807E-02 | 3.1222E-01 | -6.4927E-01 | 7.6047E-01 | -5.0141E-01 | 1.7353E-01 | -2.4318E-02 |
| 11 | -1.8889 | -1.1252E-01 | 1.2542E-01 | -1.0527E-01 | 5.7252E-03 | 5.33E-02 | -4.4298E-02 | 1.7301E-02 | -3.4849E-03 | 2.9206E-04 |
| 12 | -1.9289 | -1.6462E-01 | 1.2482E-01 | -3.8486E-02 | -1.6772E-02 | 2.156E-02 | -9.4665E-03 | 2.2159E-03 | -2.7649E-04 | 1.4487E-05 |
| 13 | -38.0175 | -7.3899E-02 | 2.432E-02 | -2.555E-04 | -4.2683E-03 | 2.1644E-03 | -5.0414E-04 | 5.8444E-05 | -3.033E-06 | 4.0624E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.1 | mm | 0.0997 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.678 for 1.68 / 19.2 the focal length is 6.101 mm and the rays meet; with the printed ones it is
  6.01 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
- Rays in the inner 85 percent of the aperture meet within 1.1 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
