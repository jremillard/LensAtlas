# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-2-lens-table-24
- source: US7206143B2
- example: Example 2 lens table 24, in text.md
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
| 2 | 2.9693 | 0.8432 | 1.60311 / 60.64 | element 1 |
| 3 | -16.864 | 0.2987 | air |  |
| 4 | -8.5522 | 0.6 | 1.58423 / 30.4 | element 2, asphere |
| 5 | 6.3335 | 0.4281 | air | asphere |
| 6 | -2.802 | 0.85 | 1.52542 / 55.7 | element 3, asphere |
| 7 | -1.8737 | 0.2 | air | asphere |
| 8 | 2.0672 | 0.94 | 1.52542 / 55.7 | element 4, asphere |
| 9 | 1.7549 | 1.6712 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 9.8341 | -1.9352E-02 | -7.6597E-03 | 1.1751E-02 | -3.02E-03 |
| 5 | 5.6454 | 7.6981E-03 | -1.2103E-02 | 1.7503E-03 | -2.1154E-05 |
| 6 | -0.3129 | 1.2046E-01 | -3.025E-02 | 2.8452E-03 | -2.1154E-05 |
| 7 | -2.808 | 1.7112E-02 | 2.8871E-03 | 8.479E-04 | -2.1154E-05 |
| 8 | -3.471 | -7.7556E-03 | -2.897E-03 | 3.6257E-04 | 0 |
| 9 | -4.4996 | -7.7876E-03 | -2.0916E-03 | 1.6683E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | lens table of Example 2 lens table 24 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
