# Miniature camera lens, 5 elements, 3.607 mm, f/7.63

- lens: US12742914B2/table-13
- source: US12742914B2
- example: Table 13, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.607
- f_number: 7.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.607 mm at f/7.63.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7526 | 0.8 | 1.543 / 56 | element 1, asphere |
| 2 | -46.3907 | 0.0238 | air | asphere |
| 3 | 11.6472 | 0.23 | 1.657 / 20.4 | element 2, asphere |
| 4 | 3.7555 | 0.2227 | air | asphere |
| 5 | infinity | 0.1 | 1.516 / 64.2 |  |
| 6 | infinity | 0.28 | 1.548 / 30 |  |
| 7 | infinity | 0.02 | 1.529 / 65.4 |  |
| 8 | infinity | 0.2 | air |  |
| 9 | 57.3964 | 0.3884 | 1.534 / 55.7 | element 3, asphere |
| 10 | -9.247 | 0.1422 | air | asphere |
| 11 | 14.178 | 0.45 | 1.647 / 21.5 | element 4, asphere |
| 12 | 4.3684 | 0.2809 | air | asphere |
| 13 | 1.0053 | 0.537 | 1.534 / 55.7 | element 5, asphere |
| 14 | 0.8126 | 0.5103 | air | asphere |
| 15 | infinity | 0.21 | air | stop |
| 16 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.44955 | -6.6593E-02 | -4.3861E-01 | 5.2571E+01 | -1.2057E+03 | 1.5E+04 | -1.1939E+05 |
| 2 | -32.007 | -2.5123E-01 | -4.8023E-01 | 9.4595E+00 | -4.1833E+00 | -8.6941E+02 | 9.3047E+03 |
| 3 | -100 | -2.3753E-01 | 2.9966E+00 | -7.4907E+01 | 1.2504E+03 | -1.3184E+04 | 9.2722E+04 |
| 4 | 7.953 | -6.3115E-02 | 2.0688E+00 | -2.8283E+01 | 2.4996E+02 | -1.4873E+03 | 6.1939E+03 |
| 9 | 98 | 3.4175E-02 | -4.1885E-01 | 2.502E+00 | -1.3731E+01 | 5.6006E+01 | -1.5468E+02 |
| 10 | -53.072 | 2.32E-01 | 3.4161E-01 | -5.7029E+00 | 2.1391E+01 | -4.8098E+01 | 7.6326E+01 |
| 11 | 58.962 | 3.0403E-01 | 3.4949E-01 | -3.6233E+00 | 1.0068E+01 | -1.7472E+01 | 2.1524E+01 |
| 12 | -8.1919 | -3.0742E-01 | 1.7875E+00 | -4.345E+00 | 6.3131E+00 | -6.2083E+00 | 4.3509E+00 |
| 13 | -3.5706 | -7.3736E-01 | 1.3525E+00 | -1.7996E+00 | 1.6389E+00 | -1.0444E+00 | 4.6397E-01 |
| 14 | -1.96123 | -8.4241E-01 | 1.1634E+00 | -1.3293E+00 | 1.1176E+00 | -6.8547E-01 | 3.0879E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.607 | mm | 0.0144 | printed | lens table of Table 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
