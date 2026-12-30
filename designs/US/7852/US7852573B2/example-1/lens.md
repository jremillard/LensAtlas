# Miniature camera lens, 2 elements, 1.063 mm

- lens: US7852573B2/example-1
- source: US7852573B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.063
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Komatsulite Mfg. Co., Ltd. from the patent "Image taking lens". It has 2
elements and 4 aspheric surfaces. The focal length is 1.063 mm.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.524 | 0.28 | 1.509 / 56.2 | element 1, asphere |
| 2 | 0.874 | 0.194 | air | asphere |
| 3 | 0.993 | 0.455 | 1.509 / 56.2 | element 2, asphere |
| 4 | -3.132 | 0.1 | air | asphere |
| 5 | infinity | 0.3 | 1.562 / 64.17 |  |
| 6 | infinity | 0.200439 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.7585 | -1.372E+00 | 4.324E+01 | -7.088E+02 | 9.589E+02 | 0 |
| 2 | -4.671 | 4.503E-01 | -7.088E+00 | 6.457E+02 | -4.539E+03 | 0 |
| 3 | -22.96 | -8.121E-01 | 3.592E+00 | -1.882E+01 | 2.366E+01 | -1.517E+02 |
| 4 | 0 | -1.474E-01 | -9.681E-01 | 2.097E+00 | -5.612E-01 | -1.253E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.063 | mm | 0.006 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
