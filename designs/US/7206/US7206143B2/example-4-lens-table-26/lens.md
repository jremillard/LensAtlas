# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-4-lens-table-26
- source: US7206143B2
- example: Example 4 lens table 26, in text.md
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
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.8735 | 0.6993 | 1.6516 / 58.55 | element 1 |
| 2 | -30.6267 | 0.2 | air |  |
| 3 | infinity | 0.4494 | air | stop |
| 4 | -4.3919 | 0.6 | 1.58423 / 30.4 | element 2, asphere |
| 5 | 13.84 | 0.2291 | air | asphere |
| 6 | -6.2424 | 0.8024 | 1.52542 / 55.7 | element 3, asphere |
| 7 | -2.1432 | 0.202 | air | asphere |
| 8 | 2.4555 | 1.1643 | 1.52542 / 55.7 | element 4, asphere |
| 9 | 2.1552 | 1.7537 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 17.7957 | -2.7562E-02 | 1.8632E-02 | 5.417E-03 |
| 5 | -0.6326 | -9.278E-04 | -3.2718E-02 | -6.9954E-03 |
| 6 | -0.6326 | 1.2433E-01 | -5.853E-02 | 6.4773E-03 |
| 7 | -0.6326 | 2.1163E-03 | 2.2047E-02 | -4.5548E-04 |
| 8 | -10.2521 | -2.1092E-02 | -7.1098E-03 | 1.9136E-03 |
| 9 | -5.5619 | -2.5049E-02 | -2.2085E-04 | 1.948E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | lens table of Example 4 lens table 26 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
