# Miniature camera lens, 6 elements, 1.58 mm, f/2

- lens: US9817215B2/embodiment-10
- source: US9817215B2
- example: Embodiment 10, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.58
- f_number: 2
- half_field_deg: 52.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens system
and photographing apparatus including the same". It has 6 elements and 12 aspheric surfaces. The
focal length is 1.58 mm at f/2, with a half field of 52.5 degrees.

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
- Half field: 52.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.206 | 0.427 | 1.545 / 56.1 | element 1, asphere |
| 2 | -3.222 | 0.261 | air | asphere |
| 3 | 1.36 | 0.275 | 1.545 / 56.1 | element 2, asphere |
| 4 | 1.667 | 0.083 | air | asphere |
| 5 | infinity | 0.111 | air | stop |
| 6 | 4.272 | 0.579 | 1.545 / 56.1 | element 3, asphere |
| 7 | -1.606 | 0.048 | air | asphere |
| 8 | -5.534 | 0.2 | 1.651 / 21.5 | element 4, asphere |
| 9 | 3.03 | 0.107 | air | asphere |
| 10 | -183.644 | 0.759 | 1.545 / 56.1 | element 5, asphere |
| 11 | -0.655 | 0.03 | air | asphere |
| 12 | 0.905 | 0.303 | 1.535 / 55.8 | element 6, asphere |
| 13 | 0.417 | 0.406 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -26.2 | 1.23E-01 | -7.38E-02 | 3.22E-02 | -7.95E-03 | -5.0E-05 | 3.64E-04 |
| 2 | -116 | 2.05E-01 | -1.57E-01 | -1.45E-02 | 1.2E-01 | -9.88E-02 | 3.14E-02 |
| 3 | 2.72 | 2.8E-02 | -1.1E+00 | 1.22E+00 | -2.15E+00 | 6.61E-01 | -5.12E-01 |
| 4 | 9.13 | -1.17E-01 | -7.73E-01 | 2.0E-01 | -6.81E+00 | -3.42E+00 | -8.51E-01 |
| 6 | 19.5 | 8.83E-03 | -1.45E-01 | -1.47E-01 | 3.39E-01 | 2.86E-01 | 2.56E-08 |
| 7 | -19.5 | -7.78E-01 | -2.0E-01 | 8.29E-01 | -6.88E-01 | -1.65E+00 | 1.74E+00 |
| 8 | 53.3 | -4.77E-01 | -1.73E+00 | 4.08E+00 | -2.29E+00 | -6.47E-01 | 5.16E-01 |
| 9 | 0 | -3.19E-01 | -1.32E-01 | 8.77E-01 | -1.36E+00 | 1.11E+00 | -3.78E-01 |
| 10 | -99 | -3.3E-03 | 2.0E-02 | -1.28E-01 | 1.06E-01 | -4.01E-02 | 1.73E-02 |
| 11 | -0.799 | 4.78E-01 | -5.02E-01 | 4.5E-01 | -6.32E-02 | -4.04E-02 | 1.08E-02 |
| 12 | -14.2 | -2.42E-01 | 5.27E-02 | 9.68E-03 | -1.12E-03 | -5.24E-04 | 1.43E-05 |
| 13 | -3.57 | -1.75E-01 | 9.25E-02 | -3.76E-02 | 9.2E-03 | -1.22E-03 | 6.87E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.58 | mm | 0.0065 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has a last row "IMG" with 0.039 mm. It belongs to the image space: the picture is sharp
  at 0.311 + 0.039 mm behind the filter.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
