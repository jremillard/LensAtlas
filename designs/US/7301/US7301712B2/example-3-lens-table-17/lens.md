# Miniature camera lens, 3 elements, 3.3 mm

- lens: US7301712B2/example-3-lens-table-17
- source: US7301712B2
- example: Example 3 lens table 17, in text.md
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
| 2 | -9.6637 | 1.7096 | 1.52542 / 55.78 | element 1, asphere |
| 3 | -0.707 | 0.141 | air | asphere |
| 4 | -5.3549 | 0.6 | 1.70514 / 41.2 | element 2, asphere |
| 5 | 0.9397 | 0.5132 | air | asphere |
| 6 | 8.2853 | 1.0344 | 1.58913 / 61.2 | element 3, asphere |
| 7 | -1.902 | 0.5 | air | asphere |
| 8 | infinity | 2 | 1.51633 / 64.14 |  |
| 9 | infinity | 0.3328 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -3.2352 | -9.9322E-02 | 2.1958E-01 | -7.8548E-01 | 8.3313E-01 |
| 3 | -3.2352 | -1.3113E-01 | 5.7473E-02 | -3.8798E-02 | 1.4136E-02 |
| 4 | 12.4633 | 1.7636E-02 | -5.3676E-02 | 3.4664E-02 | -4.4294E-03 |
| 5 | -8.4376 | -6.5555E-02 | 4.5259E-02 | -2.4528E-02 | 3.5103E-03 |
| 6 | -2.5549 | -1.5802E-01 | 1.286E-01 | -3.9408E-02 | 3.1658E-03 |
| 7 | -2.5549 | -3.2613E-02 | -2.0838E-02 | 2.3457E-02 | -4.0787E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | lens table of Example 3 lens table 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
