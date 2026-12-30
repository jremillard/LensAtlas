# Camera lens, 9 elements, 7.15 mm

- lens: US12571992B2/lens-table-6
- source: US12571992B2
- example: Lens table 6, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.15
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 9 elements and 6 aspheric surfaces. The focal length is 7.15 mm.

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
| 1 | 2.755 | 1.032 | 1.544 / 56.1 | element 1, asphere |
| 2 | 9.161 | 0.18 | air | asphere |
| 3 | 11.929 | 0.25 | 1.671 / 19.4 | element 2, asphere |
| 4 | 6.384 | 0.382 | air | asphere |
| 5 | 24.732 | 0.356 | 1.535 / 56.1 | element 3, asphere |
| 6 | 90.859 | 0.178 | air | asphere |
| 7 | -154.613 | 0.3 | 1.671 / 19.4 | element 4 |
| 8 | 44.808 | 0.106 | air |  |
| 9 | 13.249 | 0.355 | 1.567 / 38 | element 5 |
| 10 | 23.037 | 0.606 | air |  |
| 11 | 43.33 | 0.4 | 1.615 / 25.9 | element 6, conic |
| 12 | 7.218 | 0.113 | air | conic |
| 13 | 6.45 | 0.45 | 1.535 / 56.1 | element 7 |
| 14 | 8.884 | 0.209 | air |  |
| 15 | 3.158 | 0.702 | 1.567 / 38 | element 8 |
| 16 | 17.64 | 1.115 | air |  |
| 17 | -21.611 | 0.52 | 1.535 / 56.1 | element 9 |
| 18 | 3.449 | 0.25 | air |  |
| 19 | infinity | 0.21 | 1.518 / 64.2 |  |
| 20 | infinity | 0.776 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.004 | 3.762E-03 | 1.442E-02 | -4.387E-02 | 8.668E-02 | -1.155E-01 | 1.079E-01 | -7.242E-02 |
| 2 | 6.898 | -1.142E-02 | 4.251E-03 | 3.785E-04 | -1.566E-02 | 4.099E-02 | -5.772E-02 | 5.19E-02 |
| 3 | 31.7 | -1.59E-02 | -4.068E-03 | 7.261E-02 | -2.235E-01 | 4.337E-01 | -5.746E-01 | 5.352E-01 |
| 4 | 6.527 | -6.366E-03 | -2.491E-02 | 2.237E-01 | -8.821E-01 | 2.272E+00 | -4.036E+00 | 5.071E+00 |
| 5 | 99 | -7.936E-03 | -4.058E-02 | 2.001E-01 | -6.339E-01 | 1.351E+00 | -2.013E+00 | 2.142E+00 |
| 6 | 92.55 | -1.305E-02 | -1.201E-02 | 7.983E-02 | -3.069E-01 | 7.102E-01 | -1.079E+00 | 1.126E+00 |
| 11 | 99 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 12 | -9.38 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | 3.521E-02 | -1.24E-02 | 3.127E-03 | -5.498E-04 | 6.391E-05 | -4.411E-06 | 1.368E-07 |
| 2 | -3.177E-02 | 1.359E-02 | -4.076E-03 | 8.415E-04 | -1.141E-04 | 9.145E-06 | -3.288E-07 |
| 3 | -3.557E-01 | 1.693E-01 | -5.721E-02 | 1.338E-02 | -2.059E-03 | 1.872E-04 | -7.61E-06 |
| 4 | -4.567E+00 | 2.956E+00 | -1.362E+00 | 4.36E-01 | -9.202E-02 | 1.152E-02 | -6.47E-04 |
| 5 | -1.646E+00 | 9.139E-01 | -3.626E-01 | 1E-01 | -1.82E-02 | 1.959E-03 | -9.435E-05 |
| 6 | -8.268E-01 | 4.304E-01 | -1.578E-01 | 3.979E-02 | -6.56E-03 | 6.356E-04 | -2.742E-05 |
| 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.15 | mm | 0.0286 | printed | lens table of Lens table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
