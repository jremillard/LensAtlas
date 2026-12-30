# Miniature camera lens, 6 elements, 4.306 mm

- lens: US9348112B2/embodiment-1
- source: US9348112B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.306
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.306 mm.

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
| 1 | 1.9483 | 0.649 | 1.547 / 56.1 | element 1, asphere |
| 2 | -11.5949 | 0.105 | air | asphere |
| 3 | 4.1658 | 0.3 | 1.639 / 23.4 | element 2, asphere |
| 4 | 1.6978 | 0.32 | air | asphere |
| 5 | 107.8343 | 0.3 | 1.639 / 23.4 | element 3, asphere |
| 6 | 48.3653 | 0.1 | air | asphere |
| 7 | 19.1725 | 0.401 | 1.547 / 56.1 | element 4, asphere |
| 8 | 263.362 | 0.399 | air | asphere |
| 9 | -2.5449 | 0.72 | 1.547 / 56.1 | element 5, asphere |
| 10 | -0.9846 | 0.1 | air | asphere |
| 11 | 7.9794 | 0.682 | 1.547 / 56.1 | element 6, asphere |
| 12 | 1.1624 | 0.326 | air | asphere |
| 13 | infinity | 0.3 | 1.519 / 64.2 |  |
| 14 | infinity | 0.848 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | -1.9E-02 | 2.4E-02 | -2.1E-02 | 0 |
| 2 | 0 | -5.2E-02 | 1.44E-01 | -1.65E-01 | 5.3E-02 | 0 |
| 3 | 0 | -1.8E-01 | 3.53E-01 | -3.56E-01 | 1.48E-01 | -9E-03 |
| 4 | 0 | -1.86E-01 | 2.81E-01 | -2.38E-01 | 8.6E-02 | 0 |
| 5 | 0 | -3.1E-02 | -7E-03 | -2E-03 | -4E-03 | 0 |
| 6 | 0 | -9E-03 | -6E-03 | -4E-03 | 0 | 0 |
| 7 | 0 | -7.4E-02 | 3.3E-02 | 6E-03 | -6E-03 | 0 |
| 8 | 0 | -6.7E-02 | 4.3E-02 | -1.5E-02 | 1E-03 | 0 |
| 9 | -4.386 | -4.7E-02 | 5.8E-02 | -3.4E-02 | 1.1E-02 | -2E-03 |
| 10 | -3.416 | -9.4E-02 | 6.9E-02 | -3.2E-02 | 1.1E-02 | -1E-03 |
| 11 | 0 | -3.8E-02 | -1E-03 | -4E-03 | -1E-03 | 0 |
| 12 | -6.557 | -4.2E-02 | 9E-03 | -2E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.306 | mm | 0.0172 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
