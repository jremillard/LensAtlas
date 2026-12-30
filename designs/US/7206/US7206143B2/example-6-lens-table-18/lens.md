# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-6-lens-table-18
- source: US7206143B2
- example: Example 6 lens table 18, in text.md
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
| 2 | 3.8968 | 0.9226 | 1.52542 / 55.7 | element 1, asphere |
| 3 | -3.9948 | 0.2 | air |  |
| 4 | 43.0601 | 0.6 | 1.58423 / 30.4 | element 2, asphere |
| 5 | 2.6728 | 0.6191 | air |  |
| 6 | -5.8315 | 1.0602 | 1.52542 / 55.7 | element 3, asphere |
| 7 | -2.6881 | 0.2 | air | asphere |
| 8 | 1.583 | 0.8481 | 1.52542 / 55.7 | element 4, asphere |
| 9 | 1.331 | 1.5 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.9371 | -1.4317E-02 | -1.3226E-03 | -2.364E-03 | 0 |
| 4 | 0 | -2.3264E-03 | 1.2597E-02 | -1.8873E-03 | 0 |
| 6 | -100.4964 | 3.9089E-02 | -8.5671E-03 | 1.0117E-03 | 0 |
| 7 | -3.409 | 3.3244E-04 | 1.8051E-03 | 4.5537E-06 | 0 |
| 8 | -3.0523 | -7.5482E-03 | -2.9533E-03 | 6.836E-04 | -3.5377E-05 |
| 9 | -2.5972 | -1.3548E-02 | 3.9581E+00 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | lens table of Example 6 lens table 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
