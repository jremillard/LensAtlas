# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-6
- source: US7206143B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image-formation optical system, and
imaging system incorporating the same". It has 4 elements and 6 aspheric surfaces. The focal length
is 4.7 mm.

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
| 1 | infinity | 0.15 | air | stop |
| 2 | 3.0692 | 0.8643 | 1.60311 / 60.64 | element 1 |
| 3 | -9.7138 | 0.4067 | air |  |
| 4 | -3.1668 | 0.6274 | 1.57268 / 33.51 | element 2, asphere |
| 5 | 4.6548 | 0.2073 | air | asphere |
| 6 | 155.1654 | 1.0145 | 1.50913 / 56.2 | element 3, asphere |
| 7 | -2.6924 | 0.2 | air | asphere |
| 8 | 1.7906 | 0.9873 | 1.50913 / 56.2 | element 4, asphere |
| 9 | 1.651 | 1.6285 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.2357 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 4.4464 | -1.5236E-02 | 2.9696E-02 | -1.8646E-02 | 1.1479E-02 |
| 5 | -72.6121 | 5.9393E-02 | -4.5685E-02 | 6.3494E-03 | 0 |
| 6 | 0 | 8.1807E-02 | -3.284E-02 | 3.236E-03 | 0 |
| 7 | 0.0351 | -3.1521E-02 | 3.4947E-02 | -5.8668E-03 | 8.1743E-04 |
| 8 | -5.1533 | -4.2264E-02 | -6.8941E-04 | 2.0097E-03 | -1.8108E-04 |
| 9 | -1.512 | -8.7478E-02 | 1.6023E-02 | -1.889E-03 | 1.0554E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
