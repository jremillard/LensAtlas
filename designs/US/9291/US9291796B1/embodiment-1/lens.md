# Miniature camera lens, 4 elements, 2.471 mm, f/2.4

- lens: US9291796B1/embodiment-1
- source: US9291796B1
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.471
- f_number: 2.4
- half_field_deg: 42.55
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Imaging lens assembly". It
has 4 elements and 8 aspheric surfaces. The focal length is 2.471 mm at f/2.4, with a half field of
42.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.26251 | 0.465 | 1.545 / 55.9 | element 1, asphere |
| 2 | 7.65953 | 0.046 | air | asphere |
| 3 | 5.73675 | 0.24 | 1.651 / 21.5 | element 2, asphere |
| 4 | 2.42072 | 0.378 | air | asphere |
| 5 | -2.71423 | 0.607 | 1.545 / 55.9 | element 3, asphere |
| 6 | -0.69373 | 0.102 | air | asphere |
| 7 | 2.21222 | 0.352 | 1.545 / 55.9 | element 4, asphere |
| 8 | 0.61333 | 0.4 | air | asphere |
| 9 | infinity | 0.21 | 1.517 / 64.2 |  |
| 10 | infinity | 0.458 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -27.2 | 1.5E+00 | -6.93E+00 | 2.24E+01 | -3.84E+01 | 2.46E+01 | 0 |
| 2 | 19.2 | -2.75E-01 | -1.25E+00 | 7.08E+00 | -1.21E+01 | 5.81E+00 | 0 |
| 3 | 59.7 | -3.12E-01 | -1.73E+00 | 9.09E+00 | -1.46E+01 | 7.43E+00 | 0 |
| 4 | 3.37 | 8.36E-02 | -8.02E-01 | 2.87E+00 | -3.32E+00 | 1.38E+00 | 0 |
| 5 | 6.84 | 2.94E-01 | -4.23E-01 | 6.87E-01 | -6.3E-01 | 2.85E-01 | 0 |
| 6 | -4.39 | -2.42E-01 | 3.5E-01 | -3.94E-01 | 4.18E-01 | -1.66E-01 | 0 |
| 7 | -0.501 | -3.71E-01 | 1.36E-01 | 4.7E-03 | -1.08E-02 | 1.55E-03 | -1.33E-05 |
| 8 | -4.79 | -1.72E-01 | 7.68E-02 | -2.46E-02 | 3.65E-03 | -1.29E-04 | -2.28E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.471 | mm | 0.00988 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
- The patent prints A8 of surface 6 as -3.94E-03. With -0.394 the image of a point is 2.7 um wide
  per mm of focal length in place of 214, so the printed number is a misprint. The table has the
  corrected number.
