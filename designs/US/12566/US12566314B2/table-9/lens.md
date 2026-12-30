# Miniature camera lens, 5 elements, 4.317 mm, f/2.05

- lens: US12566314B2/table-9
- source: US12566314B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.317
- f_number: 2.05
- half_field_deg: 34.315
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 5 elements and 6 aspheric surfaces. The focal length is 4.317 mm at f/2.05, with a half field of
34.315 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.413 behind surface 1, as printed in the patent.
- F-number 2.05 (focal length divided by entrance pupil diameter).
- Half field: 34.315 degrees.
- Image: surface 15, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.843 | 0.255 | 1.7030 / 69.24 | element 1 |
| 2 | 35.256 | 0.15 | air |  |
| 3 | 4.415 | 0.249 | 1.6613 / 20.37 | element 2, asphere |
| 4 | 10.167 | 1.301 | air | asphere |
| 5 | -0.995 | 0.317 | 1.6613 / 20.37 | element 3, asphere |
| 6 | -1.268 | 0.066 | air | asphere |
| 7 | 34.371 | 1.154 | 1.7958 / 44.96 | element 4 |
| 8 | -4.429 | 0.648 | air |  |
| 9 | 1.942 | 0.488 | 1.5370 / 55.98 | element 5, asphere |
| 10 | 1.500 | 0.669 | air | asphere |
| 11 | infinity | 0.4 | 1.5233 / 54.52 | filter or cover glass |
| 12 | infinity | 0.475 | air |  |
| 13 | infinity | 0.4 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.33359 | air |  |
| 15 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -74.992 | 8.3439E-02 | -2.9313E-01 | 7.2916E-01 | -1.6636E+00 | 2.7132E+00 | -2.9629E+00 | 2.0278E+00 | -7.8053E-01 | 1.2797E-01 |
| 4 | -101.08 | -2.4942E-02 | -1.1957E-01 | 4.0622E-01 | -1.1011E+00 | 1.8512E+00 | -1.9335E+00 | 1.2155E+00 | -4.1923E-01 | 6.0402E-02 |
| 5 | -5.6744 | -5.6592E-01 | 9.9427E-01 | -1.4148E+00 | 1.5857E+00 | -1.1982E+00 | 5.7612E-01 | -1.6515E-01 | 2.4344E-02 | -1.2128E-03 |
| 6 | -6.7955 | -3.2717E-01 | 4.5283E-01 | -4.8649E-01 | 4.2923E-01 | -2.5611E-01 | 9.8035E-02 | -2.3048E-02 | 2.9659E-03 | -1.5157E-04 |
| 9 | -7.3418 | 2.4001E-02 | -4.5053E-02 | 2.4771E-02 | -8.4621E-03 | 1.8752E-03 | -2.6889E-04 | 2.4221E-05 | -1.2587E-06 | 2.7676E-08 |
| 10 | -1.9009 | -5.1988E-02 | 9.0438E-03 | -1.2767E-04 | -4.0945E-04 | 1.0895E-04 | -1.3886E-05 | 9.6943E-07 | -3.7896E-08 | 7.415E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.317 | mm | 0.0253 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.431 for the last distance. There the rays do not meet: they come together
  0.3336 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
