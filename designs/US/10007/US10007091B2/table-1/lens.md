# Miniature camera lens, 6 elements, 4.29 mm, f/2.05

- lens: US10007091B2/table-1
- source: US10007091B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.29
- f_number: 2.05
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AO ETHER OPTRONICS (SHENZHEN) LIMITED from the patent "Lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.29 mm at f/2.05.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.05 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.304407 | air | stop |
| 2 | 2.035556 | 0.445063 | 1.666 / 55.066 | element 1, asphere |
| 3 | 4.906115 | 0.088751 | air | asphere |
| 4 | 3.629075 | 0.219358 | 1.640 / 23.527 | element 2, asphere |
| 5 | 2.406256 | 0.403993 | air | asphere |
| 6 | 14.355461 | 0.615551 | 1.544 / 56.094 | element 3, asphere |
| 7 | -6.029564 | 0.535193 | air | asphere |
| 8 | -1.798168 | 0.298438 | 1.640 / 23.527 | element 4, asphere |
| 9 | -2.709254 | 0.034174 | air | asphere |
| 10 | -21.837734 | 0.62244 | 1.535 / 55.711 | element 5, asphere |
| 11 | -1.680993 | 0.679152 | air | asphere |
| 12 | -9.874585 | 0.409935 | 1.535 / 55.711 | element 6, asphere |
| 13 | 2.004740 | 0.23 | air | asphere |
| 14 | infinity | 0.145 | 1.517 / 64.167 | filter or cover glass |
| 15 | infinity | 0.705637 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.77963 | 1.5045E-02 | 1.1639E-02 | -3.71E-03 | 2.58E-04 | 4.086E-03 | -6.7E-04 |
| 3 | 5.226127 | -3.827E-02 | 3.041E-02 | 1.7873E-02 | -4.854E-02 | 4.8415E-02 | -1.774E-02 |
| 4 | 1.556924 | -1.0167E-01 | 9.3473E-02 | -3.026E-02 | -1.649E-02 | 3.5453E-02 | -2.007E-02 |
| 5 | -1.13035 | -3.958E-02 | 6.5005E-02 | -3.746E-02 | 4.0416E-02 | -2.105E-02 | 3.384E-03 |
| 6 | 0.268265 | -2.575E-02 | -5.375E-02 | 3.0347E-02 | 2.1341E-02 | -6.264E-02 | 3.0591E-02 |
| 7 | -1.09192 | -3.321E-02 | -3.457E-02 | -2.46E-03 | 6.557E-03 | -5.26E-03 | 1.493E-03 |
| 8 | -0.2748 | 5.5557E-02 | -1.0699E-01 | 9.0366E-02 | -3.211E-02 | 8.007E-03 | -1.34E-03 |
| 9 | 0 | -1E-02 | -3.699E-02 | 3.8258E-02 | -8.29E-03 | -4.1E-04 | 2.27E-04 |
| 10 | -14.8217 | -5.49E-02 | 1.6496E-02 | -3.05E-03 | 3.27E-04 | -4E-04 | 9.3E-05 |
| 11 | -0.73179 | 7.1355E-02 | -3.239E-02 | 1.3139E-02 | -2.51E-03 | 2.54E-04 | -1.6E-05 |
| 12 | 0 | -6.215E-02 | 1.2503E-02 | -5.8E-04 | -3.3E-05 | 1.97E-06 | 6.43E-08 |
| 13 | -9.4581 | -3.722E-02 | 7.015E-03 | -1.02E-03 | 9.09E-05 | -4.9E-06 | 1.31E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.29 | mm | 0.0172 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
