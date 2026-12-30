# Miniature camera lens, 3 elements, 2.85 mm, f/2.5

- lens: US8537474B1/example-1
- source: US8537474B1
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.85
- f_number: 2.5
- half_field_deg: 31.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system". It has
3 elements and 6 aspheric surfaces. The focal length is 2.85 mm at f/2.5, with a half field of 31.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.5 (focal length divided by entrance pupil diameter).
- Half field: 31.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.090 | 0.427 | 1.544 / 55.9 | element 1, asphere |
| 2 | 8.361 | 0.042 | air | asphere |
| 3 | infinity | 0.413 | air | stop |
| 4 | -1.143 | 0.566 | 1.634 / 23.8 | element 2, asphere |
| 5 | -1.638 | 0.431 | air | asphere |
| 6 | 1.330 | 0.464 | 1.544 / 55.9 | element 3, asphere |
| 7 | 1.057 | 0.5 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 9 | infinity | 0.267 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.080031 | 1.0641E-02 | -1.5747E-01 | 3.7791E-01 | -6.4855E-01 | -1.4141E+00 | 0 |
| 2 | 0 | -8.3465E-02 | 6.9562E-02 | -1.1884E+00 | -6.2387E-01 | 3.3805E+00 | 0 |
| 4 | 0.72447 | -9.7511E-02 | 1.2697E-01 | 1.8885E+00 | -5.7166E+00 | -2.1631E+00 | 7.2831E+00 |
| 5 | -3.6823 | -2.6228E-01 | 5.9457E-01 | -2.0606E-01 | 1.9165E-01 | -2.9121E-01 | 2.3209E-01 |
| 6 | -7.8188 | -3.1187E-01 | 2.1103E-01 | -5.91E-02 | 2.7403E-04 | -2.1912E-03 | 1.7612E-03 |
| 7 | -5.1165 | -2.2174E-01 | 1.252E-01 | -5.5857E-02 | 1.1596E-02 | -2.7258E-04 | -3.9578E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.85 | mm | 0.0114 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
