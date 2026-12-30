# Miniature camera lens, 4 elements

- lens: US8953263B2/example-2
- source: US8953263B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Optical unit and image pickup unit". It
has 4 elements and 7 aspheric surfaces. The patent prints no focal length; the table gives 2.267 mm.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.809 | 0.813 | 1.531 / 56 | element 1, asphere |
| 2 | 1592.2 | 0.487 | air | asphere |
| 3 | 64.816 | 0.558 | 1.531 / 56 | element 2, asphere |
| 4 | -2.347 | 0.24 | air | asphere |
| 5 | -11.603 | 0.734 | 1.834 / 37.3 | element 3, asphere |
| 6 | -0.935 | 0.268 | air | asphere |
| 7 | -0.538 | 0.4 | 1.585 / 29 | element 4, asphere |
| 8 | -1100 | 0.2 | air | conic |
| 9 | infinity | 0.1 | 1.517 / 64.2 |  |
| 10 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.451 | 2.64E-02 | 8.57E-03 | -1.45E-03 | 1.01E-03 |
| 2 | 1 | 1.19E-01 | -9.69E-02 | 5.61E-02 | -1.52E-02 |
| 3 | 1 | -2.23E-01 | 1.61E-01 | -6.37E+00 | 1.73E+01 |
| 4 | 0.451 | -3.87E-01 | -1.64E-01 | -7.84E-01 | -6.71E-01 |
| 5 | -1 | -2.02E-01 | -1.89E-01 | 1.92E-01 | -6.71E-01 |
| 6 | -0.85 | 1.54E-01 | -2.09E-01 | -2.35E-02 | 1.1E-01 |
| 7 | -1 | 8.23E-01 | -1.49E+00 | 1.14E+00 | -2.57E-01 |
| 8 | -1 | 4.69E-02 | -1.14E-01 | 4.58E-02 | -7E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.2 | mm | 0.045 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 2.267 mm follows from the table.
