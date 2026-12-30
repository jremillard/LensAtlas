# Miniature camera lens, 6 elements, 4.283 mm

- lens: US9046672B2/embodiment-13
- source: US9046672B2
- example: Embodiment 13, in text.md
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
| 2 | 2.373 | 0.431 | 1.544 / 56.1 | element 1, asphere |
| 3 | 5.456 | 0.151 | air | asphere |
| 4 | 3.291 | 0.435 | 1.544 / 56.1 | element 2, asphere |
| 5 | 7.298 | 0.13 | air | asphere |
| 6 | -11.917 | 0.486 | 1.544 / 56.1 | element 3, asphere |
| 7 | -1.881 | 0.153 | air | asphere |
| 8 | -1.322 | 0.399 | 1.632 / 23.4 | element 4, asphere |
| 9 | -8.22 | 0.254 | air | asphere |
| 10 | 6.739 | 0.98 | 1.583 / 34.3 | element 5, asphere |
| 11 | -1.743 | 0.581 | air | asphere |
| 12 | -2.388 | 0.3 | 1.555 / 45.7 | element 6, asphere |
| 13 | 2.818 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.516 / 64.2 |  |
| 15 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.72E-02 | 8.04E-03 | -9.18E-03 | -1.63E-02 |
| 3 | 0 | -1.46E-01 | 1.03E-01 | -1.01E-01 | -1.92E-03 |
| 4 | 0 | -2.31E-01 | 6.13E-02 | -5.76E-02 | -4.18E-02 |
| 5 | 0 | -2.26E-01 | -4.47E-02 | 3.97E-02 | -7.93E-04 |
| 6 | 0 | -1.25E-01 | -6.46E-02 | 3.39E-02 | 2.02E-02 |
| 7 | 0 | 7.66E-03 | -1.4E-02 | -7.64E-03 | 6.38E-03 |
| 8 | 0 | 1.13E-01 | 3.36E-02 | 4.54E-03 | 5.67E-05 |
| 9 | 0 | -3.05E-02 | 5.26E-02 | -1.59E-04 | -3.91E-03 |
| 10 | 0 | -8.25E-02 | 7.05E-03 | -3.65E-03 | 2.73E-04 |
| 11 | 0 | 9.91E-02 | -6.56E-02 | 2.19E-02 | -2.89E-03 |
| 12 | 0 | 3.49E-02 | -9.59E-02 | 4.51E-02 | -7.24E-03 |
| 13 | 0 | -1.02E-01 | 1.68E-02 | -1.61E-03 | 6.67E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.283 | mm | 0.0171 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
