# Camera lens, 9 elements, 7.1 mm

- lens: US12571992B2/lens-table-2
- source: US12571992B2
- example: Lens table 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 9 elements and 6 aspheric surfaces. The focal length is 7.1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.756 | 1.038 | 1.544 / 56.1 | element 1, asphere |
| 2 | 8.803 | 0.122 | air | asphere |
| 3 | 10.907 | 0.25 | 1.671 / 19.4 | element 2, asphere |
| 4 | 6.222 | 0.358 | air | asphere |
| 5 | 20.775 | 0.351 | 1.535 / 56.1 | element 3, asphere |
| 6 | 108.536 | 0.296 | air | asphere |
| 7 | -42.778 | 0.3 | 1.671 / 19.4 | element 4 |
| 8 | 149.69 | 0.093 | air |  |
| 9 | 17.194 | 0.352 | 1.535 / 56.1 | element 5 |
| 10 | 28.686 | 0.589 | air |  |
| 11 | 47.185 | 0.4 | 1.635 / 23.9 | element 6 |
| 12 | 7.238 | 0.118 | air |  |
| 13 | 6.306 | 0.45 | 1.535 / 56.1 | element 7 |
| 14 | 8.481 | 0.175 | air |  |
| 15 | 3.033 | 0.729 | 1.567 / 38 | element 8 |
| 16 | 15.902 | 1.145 | air |  |
| 17 | -21.675 | 0.531 | 1.535 / 56.1 | element 9 |
| 18 | 3.48 | 0.25 | air |  |
| 19 | infinity | 0.21 | 1.518 / 64.2 |  |
| 20 | infinity | 0.733 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.9978 | 5.126E-03 | 7.524E-03 | -2.282E-02 | 4.522E-02 | -5.923E-02 | 5.374E-02 | -3.474E-02 |
| 2 | 7.346 | -1.17E-02 | 4.386E-03 | -3.637E-03 | 5.203E-03 | -6.461E-03 | 5.981E-03 | -4.229E-03 |
| 3 | 31.18 | -1.33E-02 | -1.067E-03 | 4.841E-02 | -1.539E-01 | 3.114E-01 | -4.354E-01 | 4.312E-01 |
| 4 | 6.916 | -4.343E-03 | -7.308E-03 | 1.017E-01 | -4.3E-01 | 1.171E+00 | -2.19E+00 | 2.891E+00 |
| 5 | 94.37 | -1.436E-02 | 1.147E-02 | -6.496E-02 | 2.259E-01 | -5.297E-01 | 8.626E-01 | -9.986E-01 |
| 6 | -90 | -1.239E-02 | -2.771E-03 | -1.242E-03 | 2.232E-02 | -7.18E-02 | 1.249E-01 | -1.38E-01 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | 1.624E-02 | -5.505E-03 | 1.341E-03 | -2.286E-04 | 2.59E-05 | -1.75E-06 | 5.337E-08 |
| 2 | 2.277E-03 | -9.128E-04 | 2.644E-04 | -5.324E-05 | 7.029E-06 | -5.447E-07 | 1.873E-08 |
| 3 | -3.064E-01 | 1.566E-01 | -5.704E-02 | 1.444E-02 | -2.414E-03 | 2.394E-04 | -1.067E-05 |
| 4 | -2.733E+00 | 1.856E+00 | -8.979E-01 | 3.016E-01 | -6.685E-02 | 8.784E-03 | -5.183E-04 |
| 5 | 8.328E-01 | -5.018E-01 | 2.165E-01 | -6.522E-02 | 1.303E-02 | -1.554E-03 | 8.365E-05 |
| 6 | 1.033E-01 | -5.373E-02 | 1.95E-02 | -4.857E-03 | 7.934E-04 | -7.677E-05 | 3.344E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.1 | mm | 0.051 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
