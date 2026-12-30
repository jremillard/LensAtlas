# Miniature camera lens, 6 elements, 4.25 mm

- lens: US9348112B2/embodiment-2
- source: US9348112B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.25
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.25 mm.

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
| 1 | 2.032 | 0.593 | 1.547 / 56.1 | element 1, asphere |
| 2 | -55.8755 | 0.109 | air | asphere |
| 3 | 3.7856 | 0.3 | 1.639 / 23.4 | element 2, asphere |
| 4 | 1.7117 | 0.286 | air | asphere |
| 5 | 3.8935 | 0.354 | 1.639 / 23.4 | element 3, asphere |
| 6 | 3.3238 | 0.1 | air | asphere |
| 7 | 13.9523 | 0.576 | 1.547 / 56.1 | element 4, asphere |
| 8 | -5.0612 | 0.349 | air | asphere |
| 9 | -1.7112 | 0.632 | 1.547 / 56.1 | element 5, asphere |
| 10 | -0.9824 | 0.1 | air | asphere |
| 11 | 5.4508 | 0.739 | 1.547 / 56.1 | element 6, asphere |
| 12 | 1.1514 | 0.323 | air | asphere |
| 13 | infinity | 0.3 | 1.519 / 64.2 |  |
| 14 | infinity | 0.848 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | -1.7E-02 | 2.2E-02 | -2E-02 | 0 |
| 2 | 0 | -5.1E-02 | 1.29E-01 | -1.53E-01 | 4.9E-02 | 0 |
| 3 | 0 | -1.5E-01 | 3.24E-01 | -3.37E-01 | 1.37E-01 | -8E-03 |
| 4 | 0 | -1.85E-01 | 2.92E-01 | -2.51E-01 | 8.7E-02 | 0 |
| 5 | 0 | -1.52E-01 | 3.8E-02 | -1.6E-02 | 1E-03 | 0 |
| 6 | 0 | -1.15E-01 | 2.3E-02 | -1.3E-02 | 6E-03 | 0 |
| 7 | 0 | -3.2E-02 | 1.2E-02 | 3E-03 | -1E-03 | 0 |
| 8 | 0 | -1.4E-02 | 1.5E-02 | -1E-03 | -2E-03 | 0 |
| 9 | -4.67 | -4.2E-02 | 5.4E-02 | -3.4E-02 | 1.1E-02 | -2E-03 |
| 10 | -3.188 | -8.1E-02 | 6.2E-02 | -3.3E-02 | 1.2E-02 | -2E-03 |
| 11 | 0 | -7.1E-02 | 4E-03 | 3E-03 | -1E-03 | 0 |
| 12 | -6.364 | -4.4E-02 | 9E-03 | -2E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.25 | mm | 0.017 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
