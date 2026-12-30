# Miniature camera lens, 4 elements, 2.95 mm

- lens: US11125973B2/table-5
- source: US11125973B2
- example: Table 5, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.95
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system comprising four lenses of ++++ refractive powers". It has 4 elements and 8 aspheric surfaces.
The focal length is 2.95 mm.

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
| 1 | 2.196 | 0.72 | 1.6174 / 23.52 | element 1, asphere |
| 2 | 2 | 0.255 | air | asphere |
| 3 | 1.653 | 0.542 | 1.5354 / 56.09 | element 2, asphere |
| 4 | 2.479 | 0.436 | air | asphere |
| 5 | 84 | 0.646 | 1.5354 / 56.09 | element 3, asphere |
| 6 | -2.976 | 0.1 | air | asphere |
| 7 | 1.22 | 0.539 | 1.5354 / 56.09 | element 4, asphere |
| 8 | 1.268 | 0.662 | air | asphere |
| 9 | infinity | 0.221 | 1.5084 / 64.17 |  |
| 10 | infinity | 0.511 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.5738 | -2.77E-02 | 4.3E-02 | -6.655E-02 | 5.758E-02 | -2.724E-02 | 6.32E-03 | -6.1E-04 |
| 2 | -2.23 | -8.218E-02 | 2.123E-02 | 2.339E-02 | -1.584E-02 | 2.38E-03 | 1.5E-04 | -5E-05 |
| 3 | -5.729 | 7.55E-03 | -1.605E-01 | 1.358E-01 | -5.344E-02 | 1.445E-02 | -2.78E-03 | 2.5E-04 |
| 4 | -1.245 | 1.81E-02 | -1.882E-01 | 1.071E-01 | -9.16E-03 | -1.38E-02 | 5.97E-03 | -7.8E-04 |
| 5 | 92.09 | 2.166E-01 | -2.283E-01 | 1.68E-01 | -9.043E-02 | 2.967E-02 | -4.07E-03 | -3E-05 |
| 6 | -24.96 | -1.075E-02 | -6.222E-02 | 1.896E-01 | -2.039E-01 | 1.097E-01 | -2.89E-02 | 2.94E-03 |
| 7 | -1.159 | -5.739E-02 | -3.244E-02 | 6.72E-03 | 1.84E-03 | -4.5E-04 | -1.7E-06 | -1.7E-14 |
| 8 | -0.9965 | 1.652E-02 | -1.168E-01 | 6.639E-02 | -2.008E-02 | 3.56E-03 | -3.4E-04 | 1E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.95 | mm | 0.0118 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
