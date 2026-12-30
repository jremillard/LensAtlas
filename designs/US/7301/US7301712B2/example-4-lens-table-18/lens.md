# Miniature camera lens, 3 elements, 3.3 mm

- lens: US7301712B2/example-4-lens-table-18
- source: US7301712B2
- example: Example 4 lens table 18, in text.md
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
| 2 | -3.756 | 1.197 | 1.52542 / 55.78 | element 1, asphere |
| 3 | -0.7727 | 0.1 | air | asphere |
| 4 | 6.21 | 0.6 | 1.58423 / 30.49 | element 2, asphere |
| 5 | 0.9511 | 0.5038 | air | asphere |
| 6 | 4.5116 | 0.7107 | 1.52542 / 55.78 | element 3, asphere |
| 7 | 29.5761 | 0.7 | air | asphere |
| 8 | infinity | 1 | 1.51633 / 64.14 |  |
| 9 | infinity | 0.3371 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 1.8547 | -1.9182E-01 | 1.5418E-01 | -6.5395E-01 | 5.0643E-01 |
| 3 | -2.9572 | -1.5178E-01 | -1.5283E-02 | 5.6949E-02 | -5.1828E-02 |
| 4 | 0 | 5.6577E-02 | 3.2526E-02 | -1.9586E-02 | 2.2295E-03 |
| 5 | -6.2752 | 4.2023E-02 | 4.1358E-02 | 4.5499E-03 | -9.1887E-03 |
| 6 | 0 | -3.9926E-02 | 3.5414E-02 | -1.9119E-02 | 2.5213E-03 |
| 7 | 0 | 4.4096E-02 | -1.3953E-02 | -1.1535E-03 | -1.3319E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | lens table of Example 4 lens table 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
