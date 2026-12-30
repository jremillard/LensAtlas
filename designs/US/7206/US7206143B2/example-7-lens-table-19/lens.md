# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-7-lens-table-19
- source: US7206143B2
- example: Example 7 lens table 19, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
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
imaging system incorporating the same". It has 4 elements and 8 aspheric surfaces. The focal length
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
| 2 | 4.2226 | 0.8904 | 1.52542 / 55.7 | element 1, asphere |
| 3 | -3.7513 | 0.2 | air | asphere |
| 4 | 32.1671 | 0.6 | 1.58423 / 30.4 | element 2, asphere |
| 5 | 2.0997 | 0.3982 | air | asphere |
| 6 | 143.1654 | 1.0976 | 1.52542 / 55.7 | element 3, asphere |
| 7 | -3.1397 | 0.4638 | air | asphere |
| 8 | 1.6585 | 0.8 | 1.52542 / 55.7 | element 4, asphere |
| 9 | 1.3917 | 1.5 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.2181 | -1.2931E-02 | 9.7714E-03 | -1.2065E-02 | -9.3729E-05 |
| 3 | -0.3492 | 1.3343E-02 | 6.9215E-03 | -8.5398E-03 | -9.3729E-05 |
| 4 | -0.3492 | -2.5854E-02 | 7.9194E-03 | 1.7619E-03 | -9.3729E-05 |
| 5 | -0.3492 | -3.2749E-02 | -1.4779E-02 | 4.6729E-03 | -9.3729E-05 |
| 6 | -0.3492 | 8.0638E-02 | -2.514E-02 | 2.647E-03 | -9.3729E-05 |
| 7 | -0.3492 | -2.687E-03 | 1.8093E-02 | -2.6323E-03 | -9.3729E-05 |
| 8 | -3.5008 | -1.6963E-02 | -3.9215E-03 | 1.3806E-03 | -9.3729E-05 |
| 9 | -2.2807 | -3.286E-02 | 2.748E-03 | -1.8399E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | lens table of Example 7 lens table 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
