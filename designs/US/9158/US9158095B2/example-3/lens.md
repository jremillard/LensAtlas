# Miniature camera lens, 6 elements

- lens: US9158095B2/example-3
- source: US9158095B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: 31.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SONY CORPORATION from the patent "Optical unit and imaging apparatus". It
has 6 elements and 6 aspheric surfaces. The patent prints no focal length; the table gives 3.696 mm, with a half field of 31.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 31.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.263 | 0.477 | 1.51 / 53.1 | element 1, asphere |
| 2 | infinity | 0.4 | 1.52 / 64.2 |  |
| 3 | infinity | 0.072 | 1.6 / 30 | element 2 |
| 4 | 4.054 | 0.601 | air | asphere |
| 5 | -2.887 | 0.07 | 1.6 / 30 | element 3, asphere |
| 6 | infinity | 0.401 | 1.52 / 64.2 |  |
| 7 | infinity | 0.5 | 1.6 / 30 | element 4 |
| 8 | -1.499 | 0.693 | air | asphere |
| 9 | -1.44 | 0.07 | 1.6 / 30 | element 5, asphere |
| 10 | infinity | 0.4 | 1.52 / 64.2 |  |
| 11 | infinity | 0.457 | 1.6 / 30 | element 6 |
| 12 | -1100.42 | 0.207 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.112 | 7.08E-02 | 5.85E-02 | -5.09E-02 | 6.7E-02 |
| 4 | 3.763 | 5.02E-02 | 1.18E-01 | -2.03E-01 | 4.01E-01 |
| 5 | -5.693 | -1.32E-01 | -2.25E-02 | 5.21E-02 | -2.12E-02 |
| 8 | 0.123 | 4.31E-02 | -1.75E-02 | 4.5E-02 | -2.43E-03 |
| 9 | -5.282 | -1.18E-01 | 8.9E-02 | -2.09E-02 | 1.65E-03 |
| 12 | -10 | 3.07E-02 | -3.15E-02 | 7.73E-03 | -6.59E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.207 | mm | 0.074 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 3.696 mm follows from the table.
