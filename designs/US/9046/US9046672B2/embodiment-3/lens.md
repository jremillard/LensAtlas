# Miniature camera lens, 6 elements, 4.283 mm

- lens: US9046672B2/embodiment-3
- source: US9046672B2
- example: Embodiment 3, in text.md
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
| 2 | 2.191 | 0.43 | 1.544 / 56.1 | element 1, asphere |
| 3 | 2.819 | 0.111 | air | asphere |
| 4 | 2.199 | 0.42 | 1.544 / 56.1 | element 2, asphere |
| 5 | 5.717 | 0.156 | air | asphere |
| 6 | -12.83 | 0.52 | 1.544 / 56.1 | element 3, asphere |
| 7 | -2.07 | 0.192 | air | asphere |
| 8 | -1.216 | 0.467 | 1.639 / 23.3 | element 4, asphere |
| 9 | -5.562 | 0.212 | air | asphere |
| 10 | 6.132 | 0.677 | 1.569 / 39.5 | element 5, asphere |
| 11 | -1.858 | 0.736 | air | asphere |
| 12 | -2.869 | 0.38 | 1.507 / 60.1 | element 6, asphere |
| 13 | 2.82 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.516 / 64.2 |  |
| 15 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.54E-02 | 4.6E-03 | 1.25E-03 | -3.08E-02 |
| 3 | 0 | -2.43E-01 | 1.14E-01 | -1.09E-01 | -3.37E-03 |
| 4 | 0 | -2.83E-01 | -1.43E-02 | 6.02E-03 | -6.49E-02 |
| 5 | 0 | -1.51E-01 | -2.01E-01 | 1.72E-01 | -4.9E-02 |
| 6 | 0 | -9.45E-02 | -1.82E-01 | 1.25E-01 | 1.03E-02 |
| 7 | 0 | -6.47E-02 | -9.26E-02 | 9.6E-02 | -1.96E-02 |
| 8 | 0 | 8.71E-03 | 6.02E-02 | 2.96E-02 | -3.56E-03 |
| 9 | 0 | -1.21E-01 | 7.85E-02 | -1.44E-02 | -1.28E-03 |
| 10 | 0 | -1.03E-01 | -1.49E-02 | -2.08E-02 | 1.15E-02 |
| 11 | 0 | 1.12E-01 | -8.26E-02 | 1.17E-02 | 3.7E-03 |
| 12 | 0 | 4.79E-02 | -9.02E-02 | 4.16E-02 | -6.45E-03 |
| 13 | 0 | -8.36E-02 | 1.05E-02 | -4.27E-04 | -8.43E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.283 | mm | 0.0171 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
