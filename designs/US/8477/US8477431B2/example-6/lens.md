# Miniature camera lens, 6 elements, 3.9 mm, f/2.8

- lens: US8477431B2/example-6
- source: US8477431B2
- example: Example 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 2.8
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.9 mm at f/2.8, with a
half field of 35.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.132490 | 0.364 | 1.535 / 56.3 | element 1, asphere |
| 2 | 4.465400 | 0.052 | air | asphere |
| 3 | infinity | 0.135 | air | stop |
| 4 | 3.865100 | 0.465 | 1.530 / 55.8 | element 2, asphere |
| 5 | -4.167200 | 0.05 | air | asphere |
| 6 | -14.538500 | 0.25 | 1.614 / 25.6 | element 3, asphere |
| 7 | 4.440400 | 0.413 | air | asphere |
| 8 | -6.649300 | 0.441 | 1.614 / 25.6 | element 4, asphere |
| 9 | -30.003500 | 0.1 | air | asphere |
| 10 | -4.201800 | 0.87 | 1.530 / 55.8 | element 5, asphere |
| 11 | -0.834360 | 0.073 | air | asphere |
| 12 | -9.504300 | 0.737 | 1.530 / 55.8 | element 6, asphere |
| 13 | 0.990160 | 0.7 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.374 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -16.2704 | 1.6985E-01 | -2.4427E-01 | 1.68734E-01 | -7.6849E-02 | 4.61782E-02 | -6.18927E-02 |
| 2 | -1 | -7.66122E-02 | -1.55709E-02 | -1.53159E-01 | 4.22633E-01 | -5.65162E-01 | 3.36529E-01 |
| 4 | -3.22716 | -5.62365E-02 | -1.29026E-01 | 3.8822E-01 | -1.07229E+00 | 1.42087E+00 | -6.82936E-01 |
| 5 | -1 | -1.13301E-01 | -9.15382E-02 | 2.03448E-01 | -4.63888E-01 | 4.54785E-01 | -1.13046E-01 |
| 6 | -1 | -1.6223E-01 | -7.03087E-02 | 3.16268E-01 | -5.39799E-01 | 3.51097E-01 | 0 |
| 7 | -21.6254 | -9.72392E-02 | -2.50975E-02 | 6.61412E-02 | -1.15542E-01 | 5.28599E-02 | 0 |
| 8 | 40.2433 | -1.6404E-01 | 2.57548E-02 | -2.06456E-01 | 2.78366E-01 | -1.77295E-01 | 5.88389E-02 |
| 9 | 256.629 | -1.01165E-01 | 1.43165E-02 | -1.7861E-03 | 8.54129E-04 | 0 | 0 |
| 10 | 3.17262 | 2.8377E-02 | 6.24502E-03 | 2.5854E-03 | -2.02839E-03 | 0 | 0 |
| 11 | -3.38873 | -1.42583E-01 | 1.53361E-01 | -1.33674E-01 | 7.0381E-02 | -1.44554E-02 | 6.49403E-04 |
| 12 | -1 | -5.98789E-02 | -1.53526E-02 | 5.10897E-03 | -9.49747E-04 | 2.46254E-04 | -3.10254E-05 |
| 13 | -6.2709 | -6.8287E-02 | 2.53868E-02 | -8.06198E-03 | 1.49041E-03 | -1.54892E-04 | 6.97045E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.0156 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
