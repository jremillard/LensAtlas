# Miniature camera lens, 4 elements

- lens: US8953263B2/example-1
- source: US8953263B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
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
has 4 elements and 8 aspheric surfaces. The patent prints no focal length; the table gives 2.26 mm.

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
| 1 | 2.568 | 0.802 | 1.531 / 56 | element 1, asphere |
| 2 | 24.305 | 0.488 | air | asphere |
| 3 | 40 | 0.532 | 1.531 / 56 | element 2, asphere |
| 4 | -3.047 | 0.238 | air | asphere |
| 5 | -20.623 | 0.759 | 1.851 / 40.1 | element 3, asphere |
| 6 | -0.95 | 0.281 | air | asphere |
| 7 | -0.553 | 0.4 | 1.585 / 29 | element 4, asphere |
| 8 | 59822.7 | 0.2 | air | asphere |
| 9 | infinity | 0.1 | 1.517 / 64.2 |  |
| 10 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.53 | 2.76E-02 | 1.18E-02 | -3.4E-03 | 1.98E-03 |
| 2 | 1 | 1.17E-01 | -9.92E-02 | 6.31E-02 | -1.9E-02 |
| 3 | 0.875 | -1.92E-01 | -2.81E-01 | -2.03E+00 | 5.97E+00 |
| 4 | -1 | -3.52E-01 | 2.51E-02 | -1.36E+00 | 2.4E-01 |
| 5 | -0.875 | -1.77E-01 | 8.35E-03 | -2.47E-02 | -4.25E-01 |
| 6 | -0.767 | 1.28E-01 | -4.52E-02 | -7.63E-02 | 6E-02 |
| 7 | -1 | 6.76E-01 | -8.58E-01 | 4.1E-01 | -2.23E-02 |
| 8 | -1 | 3E-02 | -6.82E-02 | 1.83E-02 | -2.17E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.2 | mm | 0.045 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 2.26 mm follows from the table.
