# Miniature camera lens, 3 elements, 3.3 mm

- lens: US7301712B2/example-4
- source: US7301712B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image-formation optical system, and
imaging system incorporating the same". It has 3 elements and 6 aspheric surfaces. The focal length
is 3.3 mm.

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
| 2 | -12.6294 | 1.073 | 1.52542 / 55.78 | element 1, asphere |
| 3 | -0.7143 | 0.1409 | air | asphere |
| 4 | -2.957 | 0.6 | 1.58423 / 30.49 | element 2, asphere |
| 5 | 0.8935 | 0.3713 | air | asphere |
| 6 | 3.345 | 1.3104 | 1.52542 / 55.78 | element 3, asphere |
| 7 | -2.1798 | 0.5 | air | asphere |
| 8 | infinity | 1 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.695 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 151.6475 | -2.1628E-01 | 3.0208E-01 | -1.2104E+00 | 7.1578E-01 |
| 3 | -2.9151 | -2.0522E-01 | -2.2638E-02 | 5.9992E-02 | -9.5552E-02 |
| 4 | 3.6058 | 5.2938E-02 | -4.8469E-02 | 4.4066E-02 | 2.417E-03 |
| 5 | -6.2499 | -1.9244E-02 | 4.2544E-02 | -3.3552E-02 | 9.7446E-03 |
| 6 | 0 | -1.1018E-01 | 9.8531E-02 | -4.0642E-02 | 4.6017E-03 |
| 7 | -5.6092 | -3.711E-02 | -1.1639E-04 | 1.0065E-02 | -3.0086E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
