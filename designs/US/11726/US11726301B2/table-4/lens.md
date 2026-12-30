# Miniature camera lens, 6 elements, 3.809 mm

- lens: US11726301B2/table-4
- source: US11726301B2
- example: Table 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.809
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Lens assembly and
electronic device including the same". It has 6 elements and 12 aspheric surfaces. The focal length
is 3.809 mm.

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
| 1 | 1.343954 | 0.500125 | 1.5441 / 60 | element 1, asphere |
| 2 | 6.56092 | 0.089914 | air | asphere |
| 3 | -350.037 | 0.220001 | 1.6737 / 20 | element 2, asphere |
| 4 | 5.26116 | 0.218608 | air | asphere |
| 5 | 5.232203 | 0.220404 | 1.5348 / 55.71 | element 3, asphere |
| 6 | 3.785773 | 0.163998 | air | asphere |
| 7 | 3.17023 | 0.220364 | 1.67266 / 19.2 | element 4, asphere |
| 8 | 2.967296 | 0.38286 | air | asphere |
| 9 | 6.553577 | 0.31518 | 1.53544 / 55.7 | element 5, asphere |
| 10 | -4.03722 | 0.826781 | air | asphere |
| 11 | 12.70509 | 0.27918 | 1.5441 / 56.09 | element 6, asphere |
| 12 | 1.431747 | 0.163917 | air | asphere |
| 13 | infinity | 0.11 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.438116 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.320323 | -3.111E-02 | 5.5353E-02 | -6.975E-01 |
| 2 | -69.4507 | -6.618E-02 | 1.82296E-01 | -2.22205E+00 |
| 3 | 160185.3 | -2.321E-02 | 2.4574E-01 | -1.94097E+00 |
| 4 | 3.581506 | 2.7784E-02 | 3.78442E-01 | -2.8432E+00 |
| 5 | 0 | -1.4526E-01 | 1.57149E-01 | -1.52693E+00 |
| 6 | -0.9717 | -1.4516E-01 | -4.6842E-01 | 6.144409E+00 |
| 7 | -8.01525 | -3.1106E-01 | -1.2306E-01 | 0 |
| 8 | 0 | -3.6125E-01 | 4.2896E-02 | 0 |
| 9 | 0 | -7.24E-03 | -4.5039E-01 | 0 |
| 10 | -2.67065 | 9.8891E-02 | -3.5016E-01 | 0 |
| 11 | -25.2234 | -4.7114E-01 | 4.36892E-01 | 0 |
| 12 | -10.7709 | -2.0812E-01 | 1.50863E-01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.80928 | mm | 0.0152 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
