# Miniature camera lens, 4 elements, 3.02 mm, f/0.94

- lens: US11125973B2/table-9
- source: US11125973B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.02
- f_number: 0.94
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system comprising four lenses of ++++ refractive powers". It has 4 elements and 8 aspheric surfaces.
The focal length is 3.02 mm at f/0.94.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 0.94 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0551 | 0.7972 | 1.5825 / 30.00 | element 1, asphere |
| 2 | 2.0633 | 0.276 | air | asphere |
| 3 | 1.4325 | 0.3778 | 1.5354 / 56.09 | element 2, asphere |
| 4 | 1.7861 | 0.3659 | air | asphere |
| 5 | 18.3677 | 0.6934 | 1.5354 / 56.09 | element 3, asphere |
| 6 | -4.1003 | 0.1453 | air | asphere |
| 7 | 1.2888 | 0.4129 | 1.5354 / 56.09 | element 4, asphere |
| 8 | 1.6286 | 0.5349 | air | asphere |
| 9 | infinity | 0.3051 | 1.5084 / 64.17 | filter or cover glass |
| 10 | infinity | 0.7207 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.6424 | -3.129E-02 | 5.392E-02 | -5.86E-02 | 4.136E-02 | -1.738E-02 | 3.84E-03 | -3.8E-04 |
| 2 | -5.622 | -3.6E-02 | 2.173E-02 | 1.28E-02 | -1.129E-02 | 2E-03 | -9E-05 | 0 |
| 3 | -2.107 | -5.234E-02 | -1.265E-01 | 1.054E-01 | -3.825E-02 | 9.6E-03 | -1.71E-03 | 1.4E-04 |
| 4 | -0.1051 | -6.4E-04 | -1.829E-01 | 8.824E-02 | -6.56E-03 | -9.17E-03 | 3.68E-03 | -4.5E-04 |
| 5 | 92.09 | 1.682E-01 | -1.79E-01 | 1.355E-01 | -7.045E-02 | 2.075E-02 | -2.51E-03 | -2E-05 |
| 6 | -99 | -1.202E-01 | 4.382E-02 | 1.129E-01 | -1.43E-01 | 7.327E-02 | -1.783E-02 | 1.69E-03 |
| 7 | -0.6106 | -9.522E-02 | -1.529E-02 | -3.27E-03 | 2.37E-03 | -3E-04 | -1.1E-06 | -9.6E-15 |
| 8 | -0.466 | 4.899E-02 | -1.244E-01 | 5.591E-02 | -1.479E-02 | 2.36E-03 | -2.1E-04 | 1E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.02 | mm | 0.0121 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Table 11 prints for the fifth example an entrance pupil diameter of 3.2163 and the F-number 0.94.
