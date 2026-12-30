# Miniature camera lens, 4 elements, 2.94 mm

- lens: US11125973B2/table-3
- source: US11125973B2
- example: Table 3, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.94
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system comprising four lenses of ++++ refractive powers". It has 4 elements and 8 aspheric surfaces.
The focal length is 2.94 mm.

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
| 1 | 2.205 | 0.72 | 1.6174 / 23.52 | element 1, asphere |
| 2 | 2 | 0.254 | air | asphere |
| 3 | 1.674 | 0.549 | 1.5354 / 56.09 | element 2, asphere |
| 4 | 2.527 | 0.428 | air | asphere |
| 5 | 84 | 0.658 | 1.5354 / 56.09 | element 3, asphere |
| 6 | -2.795 | 0.1 | air | asphere |
| 7 | 1.22 | 0.517 | 1.5354 / 56.09 | element 4, asphere |
| 8 | 1.249 | 0.675 | air | asphere |
| 9 | infinity | 0.221 | 1.5084 / 64.17 |  |
| 10 | infinity | 0.512 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.5908 | -2.889E-02 | 4.367E-02 | -6.635E-02 | 5.756E-02 | -2.734E-02 | 6.3E-03 | -5.9E-04 |
| 2 | -2.613 | -7.813E-02 | 2.221E-02 | 2.286E-02 | -1.587E-02 | 2.44E-03 | 1.7E-04 | -6E-05 |
| 3 | -5.692 | 3.74E-03 | -1.56E-01 | 1.348E-01 | -5.344E-02 | 1.445E-02 | -2.78E-03 | 2.5E-04 |
| 4 | -1.129 | 2.072E-02 | -1.892E-01 | 1.072E-01 | -9.16E-03 | -1.38E-02 | 5.97E-03 | -7.8E-04 |
| 5 | 92.09 | 2.21E-01 | -2.297E-01 | 1.671E-01 | -9.016E-02 | 2.971E-02 | -4.07E-03 | -3E-05 |
| 6 | -22.67 | -2.72E-03 | -6.494E-02 | 1.875E-01 | -2.03E-01 | 1.096E-01 | -2.89E-02 | 2.94E-03 |
| 7 | -0.9848 | -4.975E-02 | -4.395E-02 | 8.8E-03 | 1.84E-03 | -4.5E-04 | -1.7E-06 | -1.7E-14 |
| 8 | -0.8566 | 1.756E-02 | -1.262E-01 | 6.884E-02 | -2.031E-02 | 3.56E-03 | -3.4E-04 | 1E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.94 | mm | 0.0118 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
