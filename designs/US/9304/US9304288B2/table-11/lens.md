# Miniature camera lens, 5 elements, 3.4 mm, f/2.88

- lens: US9304288B2/table-11
- source: US9304288B2
- example: TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.4
- f_number: 2.88
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens and
photographing apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 3.4 mm at
f/2.88, with a half field of 42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- F-number 2.88 (focal length divided by entrance pupil diameter).
- Half field: 42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | -13.678 | 1.01 | 1.531 / 56.51 | element 1, asphere |
| 3 | -1.393 | 0.174 | air | asphere |
| 4 | 64.869 | 0.42 | 1.632 / 23.3 | element 2, asphere |
| 5 | 3.472 | 0.437 | air | asphere |
| 6 | -1.833 | 0.8 | 1.531 / 56.51 | element 3, asphere |
| 7 | -2.112 | 0.08 | air | asphere |
| 8 | -16.377 | 0.85 | 1.531 / 56.51 | element 4, asphere |
| 9 | -1.245 | 0.08 | air | asphere |
| 10 | 3.752 | 0.6 | 1.583 / 29.78 | element 5, asphere |
| 11 | 1.027 | 0.455 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.20 | filter or cover glass |
| 13 | infinity | 0.885 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -6.7978E-02 | -3.2804E-02 | 1.005E-02 | -3.0573E-02 | -5.1158E-02 | 0 |
| 3 | 0 | -3.6157E-03 | -1.2099E-02 | 7.3756E-02 | -5.0973E-02 | 0 | 0 |
| 4 | 0 | -1.6294E-01 | 3.3588E-02 | 2.4544E-02 | -2.0507E-02 | 0 | 0 |
| 5 | 0 | -1.3742E-01 | 5.1578E-02 | -1.0648E-02 | -5.4254E-06 | 0 | 0 |
| 6 | 0 | 5.724E-02 | 5.3561E-02 | -2.2879E-02 | 3.2595E-03 | 0 | 0 |
| 7 | 0 | -8.2418E-03 | 8.4624E-03 | 6.0369E-04 | -4.5122E-04 | 0 | 0 |
| 8 | 0 | 2.6945E-02 | -3.7827E-03 | -1.394E-03 | 2.028E-04 | 0 | 0 |
| 9 | -4.9498 | 4.2686E-03 | 7.4616E-03 | -2.4629E-03 | -1.3531E-04 | 1.1389E-04 | 0 |
| 10 | 0 | -6.3698E-02 | -7.4412E-03 | 3.7294E-03 | -5.5161E-04 | 0 | 0 |
| 11 | -4.2826 | -3.7388E-02 | 4.1846E-03 | -3.3903E-04 | 7.2894E-05 | -1.5714E-05 | 1.0847E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4 | mm | 0.0136 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
