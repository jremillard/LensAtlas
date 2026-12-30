# Miniature camera lens, 6 elements, 4.141 mm

- lens: US9046672B2/embodiment-5
- source: US9046672B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.141
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.141 mm.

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
| 2 | 1.648 | 0.377 | 1.5441 / 56.1 | element 1, asphere |
| 3 | 3.662 | 0.093 | air | asphere |
| 4 | 3.309 | 0.458 | 1.5441 / 56.1 | element 2, asphere |
| 5 | -5.055 | 0.08 | air | asphere |
| 6 | -5.26 | 0.205 | 1.6398 / 23.3 | element 3, asphere |
| 7 | 3.603 | 0.223 | air | asphere |
| 8 | 15.574 | 0.429 | 1.6398 / 23.3 | element 4, asphere |
| 9 | -5.84 | 0.446 | air | asphere |
| 10 | -2.448 | 0.346 | 1.6398 / 23.3 | element 5, asphere |
| 11 | -2.685 | 0.194 | air | asphere |
| 12 | 7.975 | 0.84 | 1.5343 / 55.7 | element 6, asphere |
| 13 | 1.775 | 0.161 | air | asphere |
| 14 | infinity | 0.27 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.58 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.546 | -2.29E-02 | -7.67E-04 | -5.68E-02 | 8.04E-02 | -3.66E-02 |
| 3 | 0 | -9.98E-02 | 8.09E-02 | 1.27E-02 | 6.78E-02 | -5.59E-02 |
| 4 | 0 | -7.31E-02 | 8.43E-02 | 1.18E-01 | -9.79E-02 | 1.49E-03 |
| 5 | -14.8 | 3.21E-02 | -1.01E-01 | -3.42E-02 | 1.31E-01 | -6.02E-02 |
| 6 | -37.7 | 8.14E-02 | -1.63E-01 | 4.79E-02 | 1.52E-01 | -6.53E-02 |
| 7 | 13 | -1.13E-02 | -8.18E-02 | 1.26E-01 | -3.84E-02 | 4.79E-03 |
| 8 | 0 | -1.05E-01 | 3.59E-02 | -8.59E-02 | 2.76E-01 | -1.94E-01 |
| 9 | 0 | -3.19E-02 | -2.04E-02 | -1.24E-03 | 1.39E-01 | -8E-02 |
| 10 | 0 | 2.27E-01 | -4E-01 | 2.98E-01 | -1.08E-01 | 1.23E-02 |
| 11 | -4.16 | 2.01E-01 | -3.13E-01 | 2.1E-01 | -7.19E-02 | 9.72E-03 |
| 12 | -263 | -1.02E-01 | -3.94E-02 | 4.1E-02 | -9.53E-03 | 7.15E-04 |
| 13 | -9.73 | -5.69E-02 | 1.1E-02 | -2.05E-03 | 2.02E-04 | -6.41E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.141 | mm | 0.0166 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
