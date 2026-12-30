# Miniature camera lens, 4 elements, 2.466 mm, f/2.4

- lens: US9291796B1/embodiment-3
- source: US9291796B1
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.466
- f_number: 2.4
- half_field_deg: 42.55
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Imaging lens assembly". It
has 4 elements and 8 aspheric surfaces. The focal length is 2.466 mm at f/2.4, with a half field of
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
| 1 | 1.2931 | 0.466 | 1.545 / 55.9 | element 1, asphere |
| 2 | 9.63023 | 0.046 | air | asphere |
| 3 | 5.41138 | 0.24 | 1.651 / 21.5 | element 2, asphere |
| 4 | 2.35484 | 0.385 | air | asphere |
| 5 | -2.70416 | 0.602 | 1.545 / 55.9 | element 3, asphere |
| 6 | -0.69407 | 0.102 | air | asphere |
| 7 | 2.21374 | 0.351 | 1.545 / 55.9 | element 4, asphere |
| 8 | 0.61316 | 0.4 | air | asphere |
| 9 | infinity | 0.21 | 1.517 / 64.2 |  |
| 10 | infinity | 0.459 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -28.5 | 1.46E+00 | -6.93E+00 | 2.25E+01 | -3.84E+01 | 2.33E+01 | 0 |
| 2 | -59.3 | -2.81E-01 | -1.28E+00 | 7.1E+00 | -1.22E+01 | 5.6E+00 | 0 |
| 3 | 54.5 | -3.18E-01 | -1.73E+00 | 9.06E+00 | -1.46E+01 | 7.22E+00 | 0 |
| 4 | 3.28 | 8.37E-02 | -8.19E-01 | 2.85E+00 | -3.27E+00 | 1.33E+00 | 0 |
| 5 | 6.83 | 2.92E-01 | -4.22E-01 | 6.88E-01 | -6.3E-01 | 2.84E-01 | 0 |
| 6 | -4.39 | -2.42E-01 | 3.49E-01 | -3.94E-01 | 4.18E-01 | -1.66E-01 | 0 |
| 7 | -0.498 | -3.71E-01 | 1.36E-01 | 4.7E-03 | -1.08E-02 | 1.55E-03 | -1.39E-05 |
| 8 | -4.79 | -1.72E-01 | 7.68E-02 | -2.46E-02 | 3.65E-03 | -1.29E-04 | -2.37E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.466 | mm | 0.00986 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
- The patent prints A8 of surface 6 as -3.94E-03. With -0.394 the image of a point is 1.3 um wide
  per mm of focal length in place of 214, so the printed number is a misprint. The table has the
  corrected number.
