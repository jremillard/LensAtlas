# Miniature camera lens, 4 elements, 2.392 mm, f/2.4

- lens: US9291796B1/embodiment-2
- source: US9291796B1
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.392
- f_number: 2.4
- half_field_deg: 43.35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Imaging lens assembly". It
has 4 elements and 8 aspheric surfaces. The focal length is 2.392 mm at f/2.4, with a half field of
43.35 degrees.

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
- Half field: 43.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.28741 | 0.467 | 1.545 / 55.9 | element 1, asphere |
| 2 | 6.88005 | 0.047 | air | asphere |
| 3 | 5.26402 | 0.247 | 1.651 / 21.5 | element 2, asphere |
| 4 | 2.51243 | 0.351 | air | asphere |
| 5 | -2.76167 | 0.603 | 1.545 / 55.9 | element 3, asphere |
| 6 | -0.6917 | 0.093 | air | asphere |
| 7 | 2.17796 | 0.366 | 1.545 / 55.9 | element 4, asphere |
| 8 | 0.6144 | 0.4 | air | asphere |
| 9 | infinity | 0.21 | 1.517 / 64.2 |  |
| 10 | infinity | 0.437 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -29.4 | 1.51E+00 | -6.99E+00 | 2.23E+01 | -3.83E+01 | 2.49E+01 | 0 |
| 2 | 42.1 | -2.68E-01 | -1.23E+00 | 7.1E+00 | -1.22E+01 | 6.25E+00 | 0 |
| 3 | 50.9 | -3.12E-01 | -1.69E+00 | 9.16E+00 | -1.45E+01 | 7E+00 | 0 |
| 4 | 3.21 | 7.7E-02 | -7.96E-01 | 2.89E+00 | -3.34E+00 | 1.39E+00 | 0 |
| 5 | 6.87 | 2.96E-01 | -4.31E-01 | 6.82E-01 | -6.32E-01 | 2.86E-01 | 0 |
| 6 | -4.33 | -2.45E-01 | 3.51E-01 | -3.93E-01 | 4.19E-01 | -1.66E-01 | 0 |
| 7 | -0.49 | -3.71E-01 | 1.36E-01 | 4.72E-03 | -1.03E-02 | 1.55E-03 | -1.3E-05 |
| 8 | -4.72 | -1.71E-01 | 7.71E-02 | -2.46E-02 | 3.65E-03 | -1.3E-04 | -2.68E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.392 | mm | 0.00957 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
- The patent prints A8 of surface 6 as -3.93E-03. With -0.393 the image of a point is 1.7 um wide
  per mm of focal length in place of 174, so the printed number is a misprint. The table has the
  corrected number.
