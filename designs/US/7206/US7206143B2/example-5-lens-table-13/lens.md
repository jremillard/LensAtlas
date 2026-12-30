# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-5-lens-table-13
- source: US7206143B2
- example: Example 5 lens table 13, in text.md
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
| 1 | 3.8466 | 0.7629 | 1.6516 / 58.55 | element 1 |
| 2 | -18.1171 | 0.1 | air |  |
| 3 | infinity | 0.4494 | air | stop |
| 4 | -4.3919 | 0.6 | 1.58423 / 30.4 | element 2, asphere |
| 5 | 12.6091 | 0.213 | air | asphere |
| 6 | -3.6435 | 0.8891 | 1.52542 / 55.7 | element 3, asphere |
| 7 | -1.8034 | 0.2 | air | asphere |
| 8 | 1.9373 | 0.8025 | 1.52542 / 55.7 | element 4, asphere |
| 9 | 1.6919 | 1.9536 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.3184 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 13.4593 | -1.1668E-02 | -2.8971E-02 | 1.7719E-02 |
| 5 | 0 | 3.5029E-02 | -3.7895E-02 | -2.0912E-02 |
| 6 | 0 | 1.5738E-01 | -4.564E-02 | -1.6164E-02 |
| 7 | -1.1579 | 1.0562E-02 | 9.7077E-03 | 1.116E-03 |
| 8 | -5.0422 | -2.1966E-02 | -8.169E-03 | 1.1173E-03 |
| 9 | -3.7633 | -3.7055E-02 | 1.2836E-03 | -8.2364E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | lens table of Example 5 lens table 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
