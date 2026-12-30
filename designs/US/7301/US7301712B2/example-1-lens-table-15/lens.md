# Miniature camera lens, 3 elements, 3.3 mm

- lens: US7301712B2/example-1-lens-table-15
- source: US7301712B2
- example: Example 1 lens table 15, in text.md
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
| 2 | -6.6854 | 1.3215 | 1.52542 / 55.78 | element 1, asphere |
| 3 | -0.7303 | 0.1459 | air | asphere |
| 4 | -30.012 | 0.6 | 1.58423 / 30.49 | element 2, asphere |
| 5 | 0.7826 | 0.6381 | air | asphere |
| 6 | 3.0717 | 1.1734 | 1.52542 / 55.78 | element 3, asphere |
| 7 | -3.9927 | 0.5 | air | asphere |
| 8 | infinity | 1 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.2812 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -27.8001 | -1.7921E-01 | 2.8337E-01 | -1.0853E+00 | 8.9415E-01 |
| 3 | -2.9582 | -1.412E-01 | 2.7136E-03 | -3.8084E-03 | -1.4846E-02 |
| 4 | 0 | 3.3297E-02 | -3.4902E-02 | 1.8527E-02 | -2.0576E-03 |
| 5 | -4.8798 | -1.8292E-02 | 4.0871E-02 | -2.415E-02 | 5.424E-03 |
| 6 | 0 | -7.1823E-02 | 2.6857E-02 | -4.1832E-03 | -4.5583E-04 |
| 7 | -35.0647 | -4.3006E-02 | 1.6318E-02 | -1.538E-03 | -4.1595E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | lens table of Example 1 lens table 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
