# Camera lens, 9 elements, 0.85 mm, f/1.95

- lens: US10564404B2/table-9
- source: US10564404B2
- example: Table 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.85
- f_number: 1.95
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and electronic
apparatus including the same". It has 9 elements and 6 aspheric surfaces. The focal length is 0.85
mm at f/1.95, with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number 1.95 (focal length divided by entrance pupil diameter).
- Half field: 90 degrees.
- Image: surface 21, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.685 | 1 | 1.804 / 46.50 | element 1 |
| 2 | 3.000 | 1.19 | air |  |
| 3 | 30.000 | 0.55 | 1.740 / 49.10 | element 2, asphere |
| 4 | 2.500 | 2.33 | air | asphere |
| 5 | -2.800 | 0.65 | 1.881 / 37.74 | element 3 |
| 6 | -93.579 | 0.81 | air |  |
| 7 | 4.964 | 1.84 | 1.805 / 40.90 | element 4, asphere |
| 8 | -4.815 | 0.34 | air | asphere |
| 9 | infinity | 0.2 | air | stop |
| 10 | infinity | 1.6 | 2.001 / 29.13 | element 5 |
| 11 | infinity | 1.6 | 2.001 / 29.13 | element 6 |
| 12 | infinity | 0.8 | air |  |
| 13 | 3.354 | 2.1 | 1.657 / 59.01 | element 7 |
| 14 | -2.736 | 0.03 | air |  |
| 15 | -2.628 | 0.4 | 1.915 / 21.12 | element 8 |
| 16 | 5.419 | 0.16 | air |  |
| 17 | 2.623 | 2.3 | 1.687 / 52.80 | element 9, asphere |
| 18 | -3.947 | 0.76 | air | asphere |
| 19 | infinity | 0.11 | 1.517 / 64.20 | filter or cover glass |
| 20 | infinity | 0.48155 | air |  |
| 21 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.693505E-02 | -5.61877E-03 | 1.102048E-03 | -1.097124E-04 | 4.200695E-06 |
| 4 | -1.0 | 1.883581E-02 | 1.241509E-03 | -3.958115E-03 | 1.820494E-03 | -2.225921E-04 |
| 7 | 0 | -7.627915E-03 | 5.479538E-04 | -2.609108E-04 | 0 | 0 |
| 8 | -1 | -1.037569E-03 | -3.243341E-04 | 0 | 0 | 0 |
| 17 | 0 | -1.164093E-02 | 1.534594E-04 | -6.081609E-05 | 2.241342E-06 | 0 |
| 18 | 0 | 2.066767E-02 | -5.400408E-03 | 1.003558E-03 | -6.124753E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.85 | mm | 0.00869 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: K of surface 4 is -1.0E+00, the patent text has 1.0E+00. Only so do the rays
  of the whole field meet (blur 14 before, 0.5 micrometers after); the next example has -1 there
  too.
- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.5 for the last distance. There the rays do not meet: they come together 0.4815
  behind the last surface, and that distance is used here. The printed one may belong to another
  focus setting or be a misprint.
