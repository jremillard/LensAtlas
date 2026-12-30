# Miniature camera lens, 6 elements, 4.28 mm

- lens: US9046672B2/embodiment-12
- source: US9046672B2
- example: Embodiment 12, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.28
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.28 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 5.427 | 0.347 | 1.549 / 51.5 | element 1, asphere |
| 3 | -68.568 | 0.05 | air | asphere |
| 4 | 5.313 | 0.657 | 1.544 / 56.1 | element 2, asphere |
| 5 | -2.91 | 0.114 | air | asphere |
| 6 | -29.572 | 0.475 | 1.622 / 24.6 | element 3, asphere |
| 7 | 2.811 | 0.504 | air | asphere |
| 8 | -4.759 | 0.547 | 1.562 / 43.1 | element 4, asphere |
| 9 | -6.888 | 0.135 | air | asphere |
| 10 | 4.476 | 0.802 | 1.544 / 56.1 | element 5, asphere |
| 11 | -1.734 | 0.369 | air | asphere |
| 12 | -1.678 | 0.3 | 1.516 / 56.5 | element 6, asphere |
| 13 | 2.752 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.516 / 64.2 |  |
| 15 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -8.48E-02 | -1.95E-02 | 1.69E-02 | -3.81E-03 |
| 3 | 0 | -4.49E-02 | 9.46E-03 | -1.23E-03 | 6.68E-03 |
| 4 | 0 | 4.7E-02 | 6.21E-03 | -1.89E-02 | -2.56E-04 |
| 5 | 0 | -3.31E-02 | -1.19E-02 | 6.37E-03 | -5.06E-03 |
| 6 | 0 | -1.08E-01 | 1.22E-02 | 1.3E-02 | 2.36E-03 |
| 7 | 0 | -5.82E-02 | 2.22E-02 | -5.86E-04 | 1.22E-03 |
| 8 | 0 | -1.63E-04 | -1.84E-02 | 1.08E-02 | -8.06E-03 |
| 9 | 0 | -1.69E-01 | 6.33E-02 | -1.42E-02 | -1.77E-03 |
| 10 | 0 | -1.63E-01 | 5.26E-02 | -2.18E-02 | 2.19E-03 |
| 11 | 0 | 1.27E-01 | -7.47E-02 | 2.19E-02 | -2.26E-03 |
| 12 | 0 | 8.82E-02 | -1E-01 | 4.7E-02 | -7.01E-03 |
| 13 | 0 | -1.01E-01 | 1.84E-02 | -2.16E-03 | 4.82E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.28 | mm | 0.0171 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
