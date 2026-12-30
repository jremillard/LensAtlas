# Miniature camera lens, 4 elements, 3.02 mm

- lens: US11125973B2/table-7
- source: US11125973B2
- example: Table 7, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.02
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system comprising four lenses of ++++ refractive powers". It has 4 elements and 8 aspheric surfaces.
The focal length is 3.02 mm.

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
| 1 | 2.0967 | 0.7238 | 1.5825 / 30 | element 1, asphere |
| 2 | 2.0633 | 0.2825 | air | asphere |
| 3 | 1.4041 | 0.3778 | 1.5354 / 56.09 | element 2, asphere |
| 4 | 1.7865 | 0.3969 | air | asphere |
| 5 | 19.0755 | 0.7053 | 1.5354 / 56.09 | element 3, asphere |
| 6 | -4.001 | 0.1453 | air | asphere |
| 7 | 1.2496 | 0.4315 | 1.5354 / 56.09 | element 4, asphere |
| 8 | 1.4968 | 0.5404 | air | asphere |
| 9 | infinity | 0.3051 | 1.5084 / 64.17 |  |
| 10 | infinity | 0.7207 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.6311 | -3.269E-02 | 4.752E-02 | -5.507E-02 | 4.047E-02 | -1.777E-02 | 3.99E-03 | -3.8E-04 |
| 2 | -7.371 | -3.513E-02 | 1.375E-02 | 1.136E-02 | -1.11E-02 | 2.16E-03 | 1E-05 | 0 |
| 3 | -1.953 | -5.978E-02 | -1.268E-01 | 1.045E-01 | -3.937E-02 | 9.38E-03 | -1.45E-03 | 1.4E-04 |
| 4 | 0.1324 | -3.49E-03 | -1.834E-01 | 8.624E-02 | -6.33E-03 | -9.06E-03 | 3.47E-03 | -4.5E-04 |
| 5 | 92.09 | 1.474E-01 | -1.624E-01 | 1.325E-01 | -7.049E-02 | 2.075E-02 | -2.51E-03 | -2E-05 |
| 6 | -99 | -1.387E-01 | 4.687E-02 | 1.168E-01 | -1.44E-01 | 7.326E-02 | -1.783E-02 | 1.69E-03 |
| 7 | -0.6865 | -1.245E-01 | -3.01E-03 | -3.73E-03 | 2E-03 | -2.2E-04 | -1.2E-06 | -5.7E-08 |
| 8 | -0.6982 | 1.949E-02 | -1.113E-01 | 5.649E-02 | -1.576E-02 | 2.52E-03 | -2.1E-04 | 1E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.02 | mm | 0.0121 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
