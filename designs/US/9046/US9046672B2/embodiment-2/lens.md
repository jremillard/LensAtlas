# Miniature camera lens, 6 elements, 4.28 mm

- lens: US9046672B2/embodiment-2
- source: US9046672B2
- example: Embodiment 2, in text.md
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
| 2 | 4.993 | 0.421 | 1.553 / 48.7 | element 1, asphere |
| 3 | -4.538 | 0.05 | air | asphere |
| 4 | -362.542 | 0.634 | 1.544 / 56.1 | element 2, asphere |
| 5 | -2.196 | 0.05 | air | asphere |
| 6 | -4.304 | 0.3 | 1.615 / 25.9 | element 3, asphere |
| 7 | 8.241 | 0.503 | air | asphere |
| 8 | -1.803 | 0.523 | 1.606 / 26.7 | element 4, asphere |
| 9 | -3.616 | 0.166 | air | asphere |
| 10 | 5.827 | 0.837 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.782 | 0.516 | air | asphere |
| 12 | -2.055 | 0.3 | 1.519 / 55.6 | element 6, asphere |
| 13 | 2.814 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.516 / 64.2 |  |
| 15 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -8.5E-02 | -3.61E-02 | 5.33E-03 | 6.32E-03 |
| 3 | 0 | -3.57E-02 | 8.73E-03 | -2.41E-02 | 2.35E-02 |
| 4 | 0 | 4.42E-02 | 1.27E-02 | -3.1E-02 | -1.44E-02 |
| 5 | 0 | -4.24E-02 | -2E-02 | 1.05E-02 | -1.16E-02 |
| 6 | 0 | -1.14E-01 | 2.37E-02 | 1.97E-02 | 4.28E-03 |
| 7 | 0 | -8.93E-02 | 1.04E-02 | -4.13E-03 | -1.42E-03 |
| 8 | 0 | -2.28E-02 | -3.35E-03 | 2.52E-02 | -7.85E-03 |
| 9 | 0 | -1.34E-01 | 8.55E-02 | -7.49E-03 | 2.26E-03 |
| 10 | 0 | -1.38E-01 | 5.11E-02 | -2.06E-02 | 3.73E-03 |
| 11 | 0 | 1.21E-01 | -7.42E-02 | 2.16E-02 | -1.6E-03 |
| 12 | 0 | 9.73E-02 | -1.05E-01 | 4.25E-02 | -5.73E-03 |
| 13 | 0 | -8.13E-02 | 8.91E-03 | -1.78E-04 | -8.58E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.28 | mm | 0.0171 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
