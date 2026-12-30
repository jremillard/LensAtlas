# Miniature camera lens, 6 elements, 2.07 mm, f/1.95

- lens: US9817215B2/table-11
- source: US9817215B2
- example: Table 11, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.07
- f_number: 1.95
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens system
and photographing apparatus including the same". It has 6 elements and 12 aspheric surfaces. The
focal length is 2.07 mm at f/1.95.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.158 | 0.383 | 1.545 / 56.1 | element 1, asphere |
| 2 | -6.309 | 0.17 | air | asphere |
| 3 | 1.715 | 0.304 | 1.651 / 21.5 | element 2, asphere |
| 4 | 1.61 | 0.124 | air | asphere |
| 5 | infinity | -0.003 | air | stop |
| 6 | 5.984 | 0.448 | 1.545 / 56.1 | element 3, asphere |
| 7 | -1.752 | 0.085 | air | asphere |
| 8 | -2.009 | 0.2 | 1.651 / 21.5 | element 4, asphere |
| 9 | -7.831 | 0.229 | air | asphere |
| 10 | -3.981 | 0.62 | 1.545 / 56.1 | element 5, asphere |
| 11 | -0.675 | 0.223 | air | asphere |
| 12 | 7.283 | 0.453 | 1.535 / 55.8 | element 6, asphere |
| 13 | 0.745 | 0.319 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.386 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -572 | 1.38E-01 | -8.4E-02 | 3.85E-02 | -9.54E-03 | -1.91E-03 | 1.07E-03 |
| 2 | -375 | 1.41E-01 | -1.31E-01 | 1.4E-02 | 1.08E-01 | -1.11E-01 | 3.84E-02 |
| 3 | 1.88 | -3.73E-02 | -5.74E-01 | 1.15E+00 | -9.89E-01 | 6.88E-01 | 1.35E-01 |
| 4 | 7.5 | -2.92E-01 | -6.02E-01 | 1.38E+00 | -2.4E+00 | -3.42E+00 | -8.51E-01 |
| 6 | 99 | -1.16E-01 | 2.36E-01 | -3.04E+00 | 1.05E+01 | -1.14E-01 | 2.08E-08 |
| 7 | 2.39 | -4.24E-02 | -7.28E-01 | 7.92E-02 | 2.28E+00 | -1.7E+00 | 1.74E+00 |
| 8 | 7.21 | 2.34E-02 | -9.52E-01 | 1.43E+00 | 2.14E+00 | -2.12E-01 | 4.26E-01 |
| 9 | 88.9 | 0 | -4.12E-01 | 6.97E-01 | -6.81E-01 | 7.65E-01 | -1.37E-01 |
| 10 | 12.9 | -4.57E-03 | 1.06E-02 | -1.64E-01 | 1.05E-01 | -2.75E-02 | -1.06E-01 |
| 11 | -0.81 | 4.29E-01 | -4.98E-01 | 4.29E-01 | -5.69E-02 | -9.97E-02 | 5.9E-02 |
| 12 | -19000 | -1.62E-01 | 6.12E-02 | -3.88E-03 | 3.27E-04 | -2.14E-04 | -1.71E-05 |
| 13 | -5.58 | -1.28E-01 | 7.14E-02 | -3.06E-02 | 6.99E-03 | -7.91E-04 | 3.71E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.07 | mm | 0.00828 | printed | lens table of Table 11 in text.md |
| ih | image height of the chief ray, magnitude | None deg | 0 | mm | 0.051 | printed | lens table of Table 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
