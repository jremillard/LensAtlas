# Miniature camera lens, 6 elements, 3.83 mm, f/2.8

- lens: US8477431B2/example-7
- source: US8477431B2
- example: Example 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.83
- f_number: 2.8
- half_field_deg: 35.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.83 mm at f/2.8, with a
half field of 35.8 degrees.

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
- Half field: 35.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.08 | air | stop |
| 2 | 2.090550 | 0.343 | 1.535 / 56.3 | element 1, asphere |
| 3 | 3.951800 | 0.154 | air | asphere |
| 4 | 4.724500 | 0.475 | 1.530 / 55.8 | element 2, asphere |
| 5 | -2.940710 | 0.07 | air | asphere |
| 6 | -5.252900 | 0.25 | 1.614 / 25.6 | element 3, asphere |
| 7 | 6.663200 | 0.521 | air | asphere |
| 8 | -7.128400 | 0.28 | 1.614 / 25.6 | element 4, asphere |
| 9 | -15.778600 | 0.1 | air | asphere |
| 10 | -3.326500 | 0.585 | 1.530 / 55.8 | element 5, asphere |
| 11 | -1.622870 | 0.144 | air | asphere |
| 12 | 3.016900 | 1.013 | 1.530 / 55.8 | element 6, asphere |
| 13 | 1.411300 | 0.7 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.324 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -15.1991 | 1.61593E-01 | -2.58555E-01 | 1.94008E-01 | -1.561E-01 | 4.61783E-02 | -6.18926E-02 |
| 3 | -1 | -1.0377E-01 | -5.78211E-02 | -1.5082E-01 | 3.46337E-01 | -5.65162E-01 | 3.36529E-01 |
| 4 | -21.3745 | -7.01595E-02 | -1.48779E-01 | 3.54536E-01 | -1.06716E+00 | 1.42087E+00 | -6.82936E-01 |
| 5 | -1 | -9.73188E-02 | -7.26591E-02 | 2.16016E-01 | -4.85999E-01 | 4.54785E-01 | -1.13046E-01 |
| 6 | -1 | -1.53933E-01 | -6.04436E-02 | 3.12052E-01 | -5.54006E-01 | 3.57863E-01 | 0 |
| 7 | -29.0546 | -1.03791E-01 | -3.11108E-02 | 7.01845E-02 | -1.12582E-01 | 5.93569E-02 | 0 |
| 8 | 39.9656 | -1.28534E-01 | 2.36548E-02 | -2.05122E-01 | 2.82044E-01 | -1.7653E-01 | 5.46829E-02 |
| 9 | 129.067 | -1.35956E-01 | 2.23357E-02 | 1.23163E-03 | 2.58147E-03 | 0 | 0 |
| 10 | 3.96666 | 3.48095E-02 | 4.82142E-03 | 3.64655E-03 | -2.4585E-03 | 0 | 0 |
| 11 | -6.76586 | -1.54873E-01 | 1.55252E-01 | -1.33285E-01 | 6.99563E-02 | -1.4726E-02 | 5.77306E-04 |
| 12 | -1 | -1.27976E-01 | -6.35168E-03 | 8.00466E-03 | 2.30316E-06 | 1.91112E-04 | -1.75106E-04 |
| 13 | -2.45285 | -9.32737E-02 | 3.10108E-02 | -8.36876E-03 | 1.46858E-03 | -1.48833E-04 | 6.27162E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.83 | mm | 0.0153 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
