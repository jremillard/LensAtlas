# Miniature camera lens, 6 elements, 4.283 mm

- lens: US9046672B2/embodiment-14
- source: US9046672B2
- example: Embodiment 14, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.283
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.283 mm.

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
| 2 | 3.766 | 0.442 | 1.544 / 56.1 | element 1, asphere |
| 3 | -8.268 | 0.05 | air | asphere |
| 4 | 6.263 | 0.34 | 1.544 / 56.1 | element 2, asphere |
| 5 | 6.596 | 0.18 | air | asphere |
| 6 | 28.489 | 0.593 | 1.544 / 56.1 | element 3, asphere |
| 7 | -3.734 | 0.18 | air | asphere |
| 8 | -1.718 | 0.324 | 1.632 / 23.4 | element 4, asphere |
| 9 | -10.508 | 0.242 | air | asphere |
| 10 | 9.953 | 1.002 | 1.563 / 42.4 | element 5, asphere |
| 11 | -1.666 | 0.647 | air | asphere |
| 12 | -2.366 | 0.3 | 1.501 / 63 | element 6, asphere |
| 13 | 2.706 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.516 / 64.2 |  |
| 15 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.6E-02 | -2.17E-02 | 1.73E-02 | -4.18E-02 |
| 3 | 0 | -2.08E-02 | -2.15E-02 | -3.71E-02 | -3.03E-02 |
| 4 | 0 | -5.91E-02 | -6.89E-03 | -5.04E-02 | -3.83E-02 |
| 5 | 0 | -1.45E-01 | 1.97E-02 | -1.32E-02 | 1.03E-02 |
| 6 | 0 | -7.81E-02 | -1.49E-02 | 3.98E-02 | -8.35E-03 |
| 7 | 0 | -7.86E-02 | -5.1E-02 | 1.29E-02 | 9.75E-03 |
| 8 | 0 | -5.08E-02 | 3.96E-02 | 3.87E-02 | -9.19E-03 |
| 9 | 0 | -7.34E-02 | 6.4E-02 | -3.7E-03 | 3.18E-03 |
| 10 | 0 | -6.76E-02 | -3.23E-02 | 1.08E-02 | -1.33E-02 |
| 11 | 0 | 9.95E-02 | -5.77E-02 | 1.65E-02 | -2.9E-03 |
| 12 | 0 | 2.54E-02 | -9.1E-02 | 4.33E-02 | -7.28E-03 |
| 13 | 0 | -1.05E-01 | 1.58E-02 | -1.28E-03 | -3.77E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.283 | mm | 0.0171 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
