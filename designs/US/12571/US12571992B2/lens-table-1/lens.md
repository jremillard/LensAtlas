# Camera lens, 9 elements, 7.14 mm

- lens: US12571992B2/lens-table-1
- source: US12571992B2
- example: Lens table 1, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.14
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 9 elements and 6 aspheric surfaces. The focal length is 7.14 mm.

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
| 1 | 2.754 | 1.026 | 1.544 / 56.1 | element 1, asphere |
| 2 | 9.036 | 0.156 | air | asphere |
| 3 | 11.438 | 0.25 | 1.671 / 19.4 | element 2, asphere |
| 4 | 6.302 | 0.367 | air | asphere |
| 5 | 22.8 | 0.351 | 1.535 / 56.1 | element 3, asphere |
| 6 | 84.507 | 0.236 | air | asphere |
| 7 | -72.785 | 0.3 | 1.671 / 19.4 | element 4 |
| 8 | 70.558 | 0.099 | air |  |
| 9 | 14.866 | 0.353 | 1.544 / 56.1 | element 5 |
| 10 | 24.986 | 0.596 | air |  |
| 11 | 43.845 | 0.4 | 1.615 / 25.9 | element 6 |
| 12 | 7.103 | 0.116 | air | conic |
| 13 | 6.293 | 0.45 | 1.535 / 56.1 | element 7 |
| 14 | 8.657 | 0.197 | air |  |
| 15 | 3.115 | 0.721 | 1.567 / 38 | element 8 |
| 16 | 17.205 | 1.125 | air |  |
| 17 | -21.689 | 0.52 | 1.535 / 56.1 | element 9 |
| 18 | 3.45 | 0.25 | air |  |
| 19 | infinity | 0.21 | 1.518 / 64.2 |  |
| 20 | infinity | 0.767 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.9953 | 4.782E-03 | 9.603E-03 | -3.034E-02 | 6.187E-02 | -8.339E-02 | 7.775E-02 | -5.155E-02 |
| 2 | 7.019 | -1.157E-02 | 3.86E-03 | -3.169E-05 | -7.384E-03 | 1.743E-02 | -2.27E-02 | 1.915E-02 |
| 3 | 31.49 | -1.472E-02 | -6.147E-03 | 8.026E-02 | -2.542E-01 | 5.203E-01 | -7.389E-01 | 7.465E-01 |
| 4 | 6.781 | -7.655E-03 | 7.127E-03 | 2.419E-03 | 1.201E-02 | -7.581E-02 | 1.738E-01 | -2.327E-01 |
| 5 | 98.52 | -1.415E-02 | 2.542E-03 | -6.202E-03 | 7.13E-03 | 6.83E-03 | -4.724E-02 | 9.668E-02 |
| 6 | 99 | -1.275E-02 | -1.292E-02 | 6.179E-02 | -1.909E-01 | 3.84E-01 | -5.314E-01 | 5.206E-01 |
| 12 | 99 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | 2.464E-02 | -8.515E-03 | 2.105E-03 | -3.63E-04 | 4.143E-05 | -2.81E-06 | 8.574E-08 |
| 2 | -1.11E-02 | 4.523E-03 | -1.298E-03 | 2.573E-04 | -3.355E-05 | 2.592E-06 | -8.992E-08 |
| 3 | -5.432E-01 | 2.852E-01 | -1.07E-01 | 2.793E-02 | -4.819E-03 | 4.936E-04 | -2.272E-05 |
| 4 | 2.028E-01 | -1.191E-01 | 4.713E-02 | -1.222E-02 | 1.93E-03 | -1.577E-04 | 4.104E-06 |
| 5 | -1.149E-01 | 8.856E-02 | -4.562E-02 | 1.562E-02 | -3.41E-03 | 4.295E-04 | -2.372E-05 |
| 6 | -3.659E-01 | 1.847E-01 | -6.624E-02 | 1.643E-02 | -2.674E-03 | 2.561E-04 | -1.092E-05 |
| 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.14 | mm | 0.0286 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
