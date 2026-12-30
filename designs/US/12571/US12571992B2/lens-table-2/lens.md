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
- f_number: 1.95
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
- Entrance pupil diameter: focal length divided by F-number.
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
| 7 | -42.778 | 0.3 | 1.671 / 19.4 | element 4, asphere |
| 8 | 149.69 | 0.093 | air | asphere |
| 9 | 17.194 | 0.352 | 1.535 / 56.1 | element 5, asphere |
| 10 | 28.686 | 0.589 | air | asphere |
| 11 | 47.185 | 0.4 | 1.635 / 23.9 | element 6, asphere |
| 12 | 7.238 | 0.118 | air | asphere |
| 13 | 6.306 | 0.45 | 1.535 / 56.1 | element 7, asphere |
| 14 | 8.481 | 0.175 | air | asphere |
| 15 | 3.033 | 0.729 | 1.567 / 38 | element 8, asphere |
| 16 | 15.902 | 1.145 | air | asphere |
| 17 | -21.675 | 0.531 | 1.535 / 56.1 | element 9, asphere |
| 18 | 3.48 | 0.25 | air | asphere |
| 19 | infinity | 0.21 | 1.518 / 64.2 |  |
| 20 | infinity | 0.733 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.9978 | 5.126E-03 | 7.524E-03 | -2.282E-02 | 4.522E-02 | -5.923E-02 | 5.374E-02 | -3.474E-02 |
| 2 | 7.346 | -1.17E-02 | 4.386E-03 | -3.637E-03 | 5.203E-03 | -6.461E-03 | 5.981E-03 | -4.229E-03 |
| 3 | 31.18 | -1.33E-02 | -1.067E-03 | 4.841E-02 | -1.539E-01 | 3.114E-01 | -4.354E-01 | 4.312E-01 |
| 4 | 6.916 | -4.343E-03 | -7.308E-03 | 1.017E-01 | -4.3E-01 | 1.171E+00 | -2.19E+00 | 2.891E+00 |
| 5 | 94.37 | -1.436E-02 | 1.147E-02 | -6.496E-02 | 2.259E-01 | -5.297E-01 | 8.626E-01 | -9.986E-01 |
| 6 | -90 | -1.239E-02 | -2.771E-03 | -1.242E-03 | 2.232E-02 | -7.18E-02 | 1.249E-01 | -1.38E-01 |
| 7 | 94.85 | -1.454E-02 | 2.571E-02 | -8.984E-02 | 1.922E-01 | -2.931E-01 | 3.267E-01 | -2.71E-01 |
| 8 | -99 | -2.274E-02 | 2.941E-02 | -3.139E-02 | -2.177E-02 | 1.191E-01 | -1.881E-01 | 1.766E-01 |
| 9 | -13.42 | -4.26E-02 | 5.083E-02 | -8.023E-02 | 8.194E-02 | -5.434E-02 | 2.312E-02 | -6.579E-03 |
| 10 | -51.15 | -2.696E-02 | 1.42E-02 | -7.599E-03 | -1.285E-02 | 2.858E-02 | -2.787E-02 | 1.688E-02 |
| 11 | -58.98 | -5.818E-02 | 5.543E-02 | -4.89E-02 | 3.027E-02 | -1.114E-02 | 6.703E-04 | 1.671E-03 |
| 12 | -2.307 | -1.137E-01 | 1.155E-01 | -1.202E-01 | 9.108E-02 | -4.787E-02 | 1.762E-02 | -4.645E-03 |
| 13 | -1.717 | -6.337E-02 | 7.883E-02 | -9.881E-02 | 7.741E-02 | -3.93E-02 | 1.355E-02 | -3.276E-03 |
| 14 | 0.7065 | -3.603E-02 | 1.51E-02 | -2.088E-02 | 1.671E-02 | -7.813E-03 | 2.367E-03 | -4.907E-04 |
| 15 | -1.014 | -2.201E-02 | 1.016E-03 | -1.567E-03 | 1.17E-03 | -5.085E-04 | 1.352E-04 | -2.305E-05 |
| 16 | 5.472 | 2.761E-02 | -1.008E-02 | 2.602E-03 | -8.114E-04 | 2.279E-04 | -4.676E-05 | 6.809E-06 |
| 17 | 9.148 | -4.818E-02 | 1.051E-02 | -1.227E-03 | 2.404E-04 | -5.972E-05 | 9.426E-06 | -9.285E-07 |
| 18 | -0.8985 | -5.439E-02 | 1.274E-02 | -2.371E-03 | 3.101E-04 | -2.361E-05 | 2.485E-07 | 1.547E-07 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | 1.624E-02 | -5.505E-03 | 1.341E-03 | -2.286E-04 | 2.59E-05 | -1.75E-06 | 5.337E-08 |
| 2 | 2.277E-03 | -9.128E-04 | 2.644E-04 | -5.324E-05 | 7.029E-06 | -5.447E-07 | 1.873E-08 |
| 3 | -3.064E-01 | 1.566E-01 | -5.704E-02 | 1.444E-02 | -2.414E-03 | 2.394E-04 | -1.067E-05 |
| 4 | -2.733E+00 | 1.856E+00 | -8.979E-01 | 3.016E-01 | -6.685E-02 | 8.784E-03 | -5.183E-04 |
| 5 | 8.328E-01 | -5.018E-01 | 2.165E-01 | -6.522E-02 | 1.303E-02 | -1.554E-03 | 8.365E-05 |
| 6 | 1.033E-01 | -5.373E-02 | 1.95E-02 | -4.857E-03 | 7.934E-04 | -7.677E-05 | 3.344E-06 |
| 7 | 1.683E-01 | -7.797E-02 | 2.65E-02 | -6.408E-03 | 1.04E-03 | -1.013E-04 | 4.456E-06 |
| 8 | -1.112E-01 | 4.869E-02 | -1.491E-02 | 3.136E-03 | -4.316E-04 | 3.499E-05 | -1.266E-06 |
| 9 | 1.964E-03 | -1.03E-03 | 4.86E-04 | -1.423E-04 | 2.439E-05 | -2.267E-06 | 8.866E-08 |
| 10 | -6.886E-03 | 1.94E-03 | -3.779E-04 | 5.007E-05 | -4.333E-06 | 2.233E-07 | -5.28E-09 |
| 11 | -1.017E-03 | 3.281E-04 | -6.829E-05 | 9.465E-06 | -8.47E-07 | 4.43E-08 | -1.027E-09 |
| 12 | 9.005E-04 | -1.312E-04 | 1.451E-05 | -1.2E-06 | 7.012E-08 | -2.562E-09 | 4.343E-11 |
| 13 | 5.658E-04 | -7.026E-05 | 6.233E-06 | -3.859E-07 | 1.585E-08 | -3.888E-10 | 4.312E-12 |
| 14 | 7.167E-05 | -7.456E-06 | 5.502E-07 | -2.817E-08 | 9.518E-10 | -1.911E-11 | 1.726E-13 |
| 15 | 2.631E-06 | -2.061E-07 | 1.113E-08 | -4.083E-10 | 9.714E-12 | -1.352E-13 | 8.351E-16 |
| 16 | -7.096E-07 | 5.315E-08 | -2.837E-09 | 1.051E-10 | -2.564E-12 | 3.698E-14 | -2.384E-16 |
| 17 | 6.037E-08 | -2.675E-09 | 8.14E-11 | -1.671E-12 | 2.206E-14 | -1.679E-16 | 5.549E-19 |
| 18 | -1.844E-08 | 1.149E-09 | -4.514E-11 | 1.156E-12 | -1.88E-14 | 1.765E-16 | -7.305E-19 |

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
- The patent prints the aspheric terms with four digits. The high ones cancel each other at full
  aperture, so the lost digits blur the image by 10 to 100 um there. At half aperture real rays meet
  well.
