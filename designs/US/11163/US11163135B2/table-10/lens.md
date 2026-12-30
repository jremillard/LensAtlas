# Miniature camera lens, 6 elements, 5.996 mm

- lens: US11163135B2/table-10
- source: US11163135B2
- example: Table 10, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.996
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Lens assembly and
electronic device including the same". It has 6 elements and 9 aspheric surfaces. The focal length
is 5.996 mm.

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
| 1 | 1.943 | 0.796 | 1.5441 / 56.1 | element 1, asphere |
| 2 | 3.242 | 0.01 | air | asphere |
| 3 | 1.864 | 0.743 | 1.5441 / 56.1 | element 2, asphere |
| 4 | 6.818 | 0.01 | air |  |
| 5 | 3.896 | 0.23 | 1.65038 / 21.52 | element 3 |
| 6 | 1.559 | 0.9 | air | asphere |
| 7 | -3.463 | 0.23 | 1.65038 / 21.52 | element 4, asphere |
| 8 | -2.859 | 0.925 | air | asphere |
| 9 | -5.078 | 0.25 | 1.5441 / 56.1 | element 5, asphere |
| 10 | -14.45 | 0.196 | air | asphere |
| 11 | -2.801 | 0.559 | 1.65038 / 21.52 | element 6, asphere |
| 12 | -4.549 | 0.01 | air |  |
| 13 | infinity | 0.11 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.555 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -3.33E-03 | 8.63E-04 | -9.12E-04 | 3.8E-04 | -8.36E-05 |
| 2 | 0 | 1.9E-05 | -1.12E-04 | -2.64E-04 | -9.37E-05 | 5E-05 |
| 3 | 0 | 3.84E-03 | -1.19E-03 | -1.05E-03 | 3.54E-06 | -8.37E-05 |
| 6 | 0 | 3.86E-02 | 4.14E-02 | -2.96E-02 | 3.49E-02 | 1.25E-03 |
| 7 | 0 | -1.29E-03 | -1.12E-03 | 4.35E-02 | -3.71E-02 | -2.06E-11 |
| 8 | 0 | 9.97E-03 | 2.27E-02 | 1.73E-02 | -1.59E-02 | -2.76E-11 |
| 9 | 0 | -6.87E-02 | 9.22E-03 | 1.68E-03 | 3.81E-04 | -1.61E-04 |
| 10 | 0 | -6.75E-03 | 3.2E-03 | -4.45E-03 | 4.44E-04 | 1.73E-05 |
| 11 | 0 | 9.49E-02 | -2.24E-02 | 1.44E-03 | 2.24E-04 | -2.47E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.996 | mm | 0.024 | printed | lens table of Table 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
