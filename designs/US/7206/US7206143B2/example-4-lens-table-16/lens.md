# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-4-lens-table-16
- source: US7206143B2
- example: Example 4 lens table 16, in text.md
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
| 2 | 3.2149 | 1.0183 | 1.52542 / 55 | element 1, asphere |
| 3 | -2.8101 | 0.2 | air |  |
| 4 | -3.0754 | 0.6 | 1.58423 / 30.4 | element 2, asphere |
| 5 | 4.1691 | 0.38 | air |  |
| 6 | -12.9082 | 1.029 | 1.52542 / 55.7 | element 3, asphere |
| 7 | -2.8135 | 0.3128 | air | asphere |
| 8 | 1.6624 | 0.8856 | 1.52542 / 55.7 | element 4, asphere |
| 9 | 1.4016 | 1.5 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.2242 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.2823 | -1.2738E-02 | 6.8177E-03 | -1.0899E-02 | 0 |
| 4 | 0 | -5.7451E-03 | 1.8548E-02 | -3.8413E-05 | 0 |
| 6 | -1143.1884 | 4.2933E-02 | -9.5662E-03 | 9.9442E-04 | 0 |
| 7 | -1.8506 | 2.3128E-03 | 6.8882E-03 | -1.2398E-04 | 0 |
| 8 | -3.7046 | -6.4475E-03 | -2.6524E-03 | 6.9705E-04 | -3.8784E-05 |
| 9 | -2.8662 | -1.2113E-02 | 6.52E-05 | 8.6272E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | lens table of Example 4 lens table 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
