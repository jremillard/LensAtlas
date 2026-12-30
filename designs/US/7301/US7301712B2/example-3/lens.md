# Miniature camera lens, 3 elements, 3.3 mm

- lens: US7301712B2/example-3
- source: US7301712B2
- example: Example 3, in text.md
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
| 2 | -9.686 | 1.6384 | 1.52542 / 55.78 | element 1, asphere |
| 3 | -0.6937 | 0.1018 | air | asphere |
| 4 | -5.1048 | 0.6 | 1.70514 / 41.2 | element 2, asphere |
| 5 | 0.8648 | 0.3762 | air | asphere |
| 6 | 6.5333 | 1.4299 | 1.52542 / 55.78 | element 3, asphere |
| 7 | -1.4995 | 1 | air | asphere |
| 8 | infinity | 1 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.7389 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -59.1814 | -1.212E-01 | 3.1625E-01 | -9.7874E-01 | 9.8482E-01 |
| 3 | -3.19 | -9.8717E-02 | 2.5463E-03 | -2.6289E-03 | 7.4538E-03 |
| 4 | 12.0804 | -2.4281E-02 | -3.1148E-02 | 2.2428E-02 | 6.2579E-04 |
| 5 | -7.2129 | -6.7698E-02 | 4.6894E-02 | -1.9662E-02 | 1.7027E-03 |
| 6 | 0 | -9.2594E-02 | 6.9802E-02 | -1.7483E-02 | -5.7216E-04 |
| 7 | -2.7819 | -5.2887E-02 | 6.656E-04 | 4.8128E-03 | -5.775E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
