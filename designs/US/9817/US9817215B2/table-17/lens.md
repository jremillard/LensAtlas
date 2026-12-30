# Miniature camera lens, 6 elements, 1.76 mm, f/1.99

- lens: US9817215B2/table-17
- source: US9817215B2
- example: Table 17, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.76
- f_number: 1.99
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens system
and photographing apparatus including the same". It has 6 elements and 12 aspheric surfaces. The
focal length is 1.76 mm at f/1.99, with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.405 | 0.453 | 1.545 / 56.1 | element 1, asphere |
| 2 | -2.952 | 0.239 | air | asphere |
| 3 | 1.364 | 0.27 | 1.545 / 56.1 | element 2, asphere |
| 4 | 1.545 | 0.113 | air | asphere |
| 5 | infinity | 0.095 | air | stop |
| 6 | 4.251 | 0.526 | 1.545 / 56.1 | element 3, asphere |
| 7 | -1.657 | 0.062 | air | asphere |
| 8 | -5.72 | 0.2 | 1.651 / 21.5 | element 4, asphere |
| 9 | 3.25 | 0.139 | air | asphere |
| 10 | 86.053 | 0.651 | 1.545 / 56.1 | element 5, asphere |
| 11 | -0.714 | 0.283 | air | asphere |
| 12 | 4.588 | 0.3 | 1.535 / 55.8 | element 6, asphere |
| 13 | 0.713 | 0.257 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -23.3 | 1.24E-01 | -7.42E-02 | 3.2E-02 | -8.17E-03 | -1.13E-04 | 4.34E-04 |
| 2 | -75.7 | 1.98E-01 | -1.56E-01 | -1.45E-02 | 1.2E-01 | -9.9E-02 | 3.2E-02 |
| 3 | 2.59 | 5.08E-02 | -1.05E+00 | 6.96E-01 | -1.04E+00 | 6.61E-01 | -5.12E-01 |
| 4 | 7.13 | -1.47E-01 | -8.84E-01 | 1.2E+00 | -7.91E+00 | -3.42E+00 | -8.51E-01 |
| 6 | 25.8 | -2.46E-02 | -1.58E-01 | -6.28E-01 | 1.38E+00 | -1.14E-01 | 1.7E-08 |
| 7 | -24.6 | -7.73E-01 | -2.04E-01 | 8.66E-01 | -5.63E-01 | -1.7E+00 | 1.74E+00 |
| 8 | 56.7 | -4.06E-01 | -1.72E+00 | 4.23E+00 | -2.13E+00 | -6.61E-01 | 4.26E-01 |
| 9 | 0 | -3.22E-01 | -1.53E-01 | 9.05E-01 | -1.33E+00 | 1.11E+00 | -3.9E-01 |
| 10 | -99 | -4.35E-02 | 4.2E-02 | -1.31E-01 | 8.53E-02 | -4.67E-02 | 3.59E-02 |
| 11 | -0.785 | 4.52E-01 | -4.85E-01 | 4.56E-01 | -6.42E-02 | -4.43E-02 | 5.62E-03 |
| 12 | -4790 | -2.12E-01 | 5.6E-02 | 8.42E-03 | -1.36E-03 | -5.98E-04 | 2.1E-05 |
| 13 | -5.55 | -1.35E-01 | 6.71E-02 | -3.19E-02 | 9.14E-03 | -1.31E-03 | 6.55E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.76 | mm | 0.00704 | printed | lens table of Table 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has a last row "IMG" with 0.044 mm. It belongs to the image space: the picture is sharp
  at 0.306 + 0.044 mm behind the filter.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
