# Camera lens, 9 elements, 5.7 mm

- lens: US12571992B2/lens-table-4
- source: US12571992B2
- example: Lens table 4, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.7
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 9 elements and 6 aspheric surfaces. The focal length is 5.7 mm.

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
| 1 | 2.174 | 0.769 | 1.544 / 56.1 | element 1, asphere |
| 2 | 4.768 | 0.085 | air | asphere |
| 3 | 6.594 | 0.25 | 1.671 / 19.4 | element 2, asphere |
| 4 | 4.588 | 0.259 | air | asphere |
| 5 | 5.432 | 0.284 | 1.661 / 20.4 | element 3, asphere |
| 6 | 5.802 | 0.178 | air | asphere |
| 7 | 9.747 | 0.319 | 1.544 / 56.1 | element 4 |
| 8 | 34.238 | 0.094 | air |  |
| 9 | -8.72 | 0.341 | 1.567 / 38 | element 5 |
| 10 | -9.595 | 0.23 | air |  |
| 11 | 14.417 | 0.34 | 1.64 / 23.5 | element 6 |
| 12 | 6.283 | 0.058 | air |  |
| 13 | 5.11 | 0.45 | 1.64 / 23.5 | element 7 |
| 14 | 8.569 | 0.544 | air |  |
| 15 | 4.164 | 0.658 | 1.544 / 56.1 | element 8 |
| 16 | 126.915 | 0.627 | air |  |
| 17 | -7.275 | 0.525 | 1.535 / 56.1 | element 9 |
| 18 | 4.572 | 0.12 | air |  |
| 19 | infinity | 0.11 | 1.518 / 64.2 |  |
| 20 | infinity | 0.76 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A5 | A7 | A9 | A11 | A13 | A15 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.04351 | 4.189E-03 | 1.472E-02 | -2.86E-01 | 1.613E+00 | -4.969E+00 | 9.723E+00 | -1.291E+01 |
| 2 | -6.401 | -4.726E-02 | 3.062E-01 | -2.004E+00 | 8.715E+00 | -2.524E+01 | 5.054E+01 | -7.186E+01 |
| 3 | 2.695 | -5.76E-02 | 2.824E-01 | -1.675E+00 | 7.444E+00 | -2.25E+01 | 4.753E+01 | -7.182E+01 |
| 4 | 0.8197 | 2.184E-02 | -4.803E-01 | 4.269E+00 | -2.279E+01 | 8.312E+01 | -2.143E+02 | 3.977E+02 |
| 5 | -1 | -4.767E-02 | 3.873E-02 | 3.35E-01 | -3.861E+00 | 1.857E+01 | -5.304E+01 | 9.946E+01 |
| 6 | -1 | -5.477E-02 | 1.833E-01 | -1.117E+00 | 4.514E+00 | -1.234E+01 | 2.355E+01 | -3.212E+01 |

| surface | A17 | A19 | A21 | A23 | A25 | A27 | A29 |
|---|---|---|---|---|---|---|---|
| 1 | 1.201E+01 | -7.923E+00 | 3.692E+00 | -1.189E+00 | 2.517E-01 | -3.152E-02 | 1.77E-03 |
| 2 | 7.351E+01 | -5.423E+01 | 2.857E+01 | -1.047E+01 | 2.536E+00 | -3.647E-01 | 2.357E-02 |
| 3 | 7.848E+01 | -6.202E+01 | 3.506E+01 | -1.38E+01 | 3.591E+00 | -5.546E-01 | 3.846E-02 |
| 4 | -5.362E+02 | 5.248E+02 | -3.689E+02 | 1.812E+02 | -5.904E+01 | 1.146E+01 | -1.002E+00 |
| 5 | -1.28E+02 | 1.151E+02 | -7.234E+01 | 3.11E+01 | -8.71E+00 | 1.43E+00 | -1.042E-01 |
| 6 | 3.167E+01 | -2.261E+01 | 1.157E+01 | -4.135E+00 | 9.807E-01 | -1.387E-01 | 8.855E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.7 | mm | 0.051 | printed | lens table of Lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
