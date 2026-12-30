# Miniature camera lens, 3 elements, 3.3 mm

- lens: US7301712B2/example-2
- source: US7301712B2
- example: Example 2, in text.md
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
| 2 | -5.7501 | 1.5214 | 1.64 / 60.1 | element 1, asphere |
| 3 | -0.8591 | 0.1 | air | asphere |
| 4 | 9.57 | 0.6 | 1.71736 / 29.5 | element 2, asphere |
| 5 | 0.8679 | 0.6846 | air | asphere |
| 6 | 66.8603 | 1.2746 | 1.52542 / 55.78 | element 3, asphere |
| 7 | -1.9604 | 0.2 | air | asphere |
| 8 | infinity | 2 | 1.51633 / 64.14 |  |
| 9 | infinity | 0.1502 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -81.2346 | -1.6822E-01 | 2.5291E-01 | -7.9239E-01 | 7.2511E-01 |
| 3 | -3.4464 | -1.1481E-01 | 1.4273E-02 | -1.9287E-03 | -2.7564E-03 |
| 4 | 0 | -3.2122E-02 | -1.409E-03 | 1.2145E-03 | 2.2021E-03 |
| 5 | -5.3622 | 1.2231E-02 | 5.9299E-03 | -1.3334E-02 | 4.7568E-03 |
| 6 | 0 | -6.4796E-02 | 7.854E-02 | -2.7986E-02 | 2.8273E-03 |
| 7 | -2.5423 | -2.7889E-02 | -1.9066E-03 | 8.8761E-03 | -2.0576E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
