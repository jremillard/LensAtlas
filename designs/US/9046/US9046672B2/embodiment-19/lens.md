# Miniature camera lens, 6 elements, 4.141 mm

- lens: US9046672B2/embodiment-19
- source: US9046672B2
- example: Embodiment 19, in text.md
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
| 2 | 1.638 | 0.365 | 1.544 / 56.1 | element 1, asphere |
| 3 | 3.058 | 0.09 | air | asphere |
| 4 | 2.717 | 0.461 | 1.544 / 56.1 | element 2, asphere |
| 5 | -6.816 | 0.089 | air | asphere |
| 6 | -6.985 | 0.205 | 1.639 / 23.3 | element 3, asphere |
| 7 | 3.564 | 0.234 | air | asphere |
| 8 | 23.122 | 0.399 | 1.639 / 23.3 | element 4, asphere |
| 9 | -7.182 | 0.491 | air | asphere |
| 10 | -4.465 | 0.486 | 1.639 / 23.3 | element 5, asphere |
| 11 | -4.657 | 0.14 | air | asphere |
| 12 | 5.645 | 0.732 | 1.534 / 55.7 | element 6, asphere |
| 13 | 1.7 | 0.161 | air | asphere |
| 14 | infinity | 0.27 | 1.516 / 64.2 |  |
| 15 | infinity | 0.58 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.555 | -2.15E-02 | -5.21E-05 | -4.99E-02 | 6.47E-02 | -2.9E-02 |
| 3 | 0 | -9.03E-02 | 5.29E-02 | 3.63E-03 | 1.02E-01 | -8.15E-02 |
| 4 | 0 | -5.75E-02 | 6.12E-02 | 3.41E-02 | 8.28E-02 | -1.03E-01 |
| 5 | -14.8 | 3.24E-02 | -1.57E-01 | 1.41E-01 | -3.03E-02 | -2.39E-02 |
| 6 | 0 | 7.95E-02 | -2.2E-01 | 3.53E-01 | -2.81E-01 | 1.28E-01 |
| 7 | 12.9 | -2.14E-02 | -1.1E-01 | 3.09E-01 | -3.2E-01 | 1.42E-01 |
| 8 | 0 | -9.36E-02 | -2.68E-02 | 6.95E-02 | 1.13E-01 | -1.32E-01 |
| 9 | 0 | -4.92E-02 | -7.57E-03 | 1.4E-03 | 1.34E-01 | -8.01E-02 |
| 10 | 0 | 8.68E-02 | -2.15E-01 | 1.3E-01 | -3.43E-02 | 1.41E-03 |
| 11 | -1.89 | 1.24E-01 | -1.81E-01 | 9.97E-02 | -2.77E-02 | 3.1E-03 |
| 12 | -148 | -9.45E-02 | -2.53E-02 | 2.77E-02 | -6.11E-03 | 4.37E-04 |
| 13 | -9.57 | -6.18E-02 | 1.28E-02 | -2.32E-03 | 2.26E-04 | -7.54E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.141 | mm | 0.0166 | printed | lens table of Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
