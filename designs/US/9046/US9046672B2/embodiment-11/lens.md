# Miniature camera lens, 6 elements, 4.28 mm

- lens: US9046672B2/embodiment-11
- source: US9046672B2
- example: Embodiment 11, in text.md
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
| 2 | 2.973 | 0.527 | 1.544 / 56.1 | element 1, asphere |
| 3 | 9.332 | 0.13 | air | asphere |
| 4 | 6.719 | 0.542 | 1.544 / 56.1 | element 2, asphere |
| 5 | -2.78 | 0.05 | air | asphere |
| 6 | -27.423 | 0.3 | 1.632 / 23.4 | element 3, asphere |
| 7 | 3.557 | 0.511 | air | asphere |
| 8 | -2.283 | 0.346 | 1.566 / 35.7 | element 4, asphere |
| 9 | -3.757 | 0.236 | air | asphere |
| 10 | 4.702 | 0.894 | 1.544 / 56.1 | element 5, asphere |
| 11 | -1.727 | 0.463 | air | asphere |
| 12 | -1.783 | 0.3 | 1.514 / 57.1 | element 6, asphere |
| 13 | 2.788 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.516 / 64.2 |  |
| 15 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -4.33E-02 | -1.23E-02 | -1.9E-02 | -1.56E-03 |
| 3 | 0 | -1.52E-01 | 1.33E-02 | -3.43E-02 | 2.34E-02 |
| 4 | 0 | -1.46E-01 | -9.41E-03 | -1.04E-02 | -2.19E-03 |
| 5 | 0 | -6.21E-02 | 2.66E-03 | -2.16E-02 | -3.05E-04 |
| 6 | 0 | -7.53E-02 | 2.47E-02 | -2.54E-02 | 1.66E-02 |
| 7 | 0 | -4.17E-02 | 4.04E-03 | 8.16E-03 | 1.45E-03 |
| 8 | 0 | -2.57E-02 | 1.06E-02 | 3.79E-02 | -8.44E-03 |
| 9 | 0 | -1.79E-01 | 8.09E-02 | -1.06E-02 | 4.04E-03 |
| 10 | 0 | -1.55E-01 | 3.1E-02 | -1.51E-02 | -3.37E-04 |
| 11 | 0 | 1.12E-01 | -7.7E-02 | 2.17E-02 | -2.36E-03 |
| 12 | 0 | 1.09E-01 | -9.86E-02 | 4.06E-02 | -5.41E-03 |
| 13 | 0 | -7.97E-02 | 1.19E-02 | -1.06E-03 | -1.66E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.28 | mm | 0.0171 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
