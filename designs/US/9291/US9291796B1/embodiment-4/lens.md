# Miniature camera lens, 4 elements, 2.496 mm, f/2.4

- lens: US9291796B1/embodiment-4
- source: US9291796B1
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.496
- f_number: 2.4
- half_field_deg: 42.25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Imaging lens assembly". It
has 4 elements and 8 aspheric surfaces. The focal length is 2.496 mm at f/2.4, with a half field of
42.25 degrees.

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
- Half field: 42.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.29429 | 0.47 | 1.545 / 55.9 | element 1, asphere |
| 2 | 6.92126 | 0.044 | air | asphere |
| 3 | 5.15559 | 0.24 | 1.651 / 21.5 | element 2, asphere |
| 4 | 2.54508 | 0.397 | air | asphere |
| 5 | -2.686 | 0.594 | 1.545 / 55.9 | element 3, asphere |
| 6 | -0.69671 | 0.108 | air | asphere |
| 7 | 2.22429 | 0.347 | 1.545 / 55.9 | element 4, asphere |
| 8 | 0.60901 | 0.4 | air | asphere |
| 9 | infinity | 0.21 | 1.517 / 64.2 |  |
| 10 | infinity | 0.465 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -29.3 | 1.49E+00 | -6.97E+00 | 2.23E+01 | -3.83E+01 | 2.49E+01 | 0 |
| 2 | 17 | -2.93E-01 | -1.24E+00 | 7.07E+00 | -1.22E+01 | 6.21E+00 | 0 |
| 3 | 49.1 | -3.15E-01 | -1.7E+00 | 9.15E+00 | -1.45E+01 | 6.91E+00 | 0 |
| 4 | 3.71 | 8.7E-02 | -7.87E-01 | 2.89E+00 | -3.35E+00 | 1.4E+00 | 0 |
| 5 | 6.86 | 2.85E-01 | -4.22E-01 | 6.88E-01 | -6.29E-01 | 2.88E-01 | 0 |
| 6 | -4.46 | -2.38E-01 | 3.47E-01 | -3.96E-01 | 4.17E-01 | -1.67E-01 | 0 |
| 7 | -0.495 | -3.71E-01 | 1.36E-01 | 4.69E-03 | -1.08E-02 | 1.54E-03 | -1.7E-05 |
| 8 | -4.78 | -1.7E-01 | 7.69E-02 | -2.46E-02 | 3.65E-03 | -1.3E-04 | -2.77E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.496 | mm | 0.00998 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints A8 of surface 6 as -3.96E-03. With -0.396 the image of a point is 1.6 um wide
  per mm of focal length in place of 206, so the printed number is a misprint. The table has the
  corrected number.
