# Miniature camera lens, 6 elements, 2.08 mm, f/1.99

- lens: US9817215B2/table-1
- source: US9817215B2
- example: Table 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.08
- f_number: 1.99
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens system
and photographing apparatus including the same". It has 6 elements and 12 aspheric surfaces. The
focal length is 2.08 mm at f/1.99, with a half field of 45 degrees.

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
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.376 | 0.55 | 1.545 / 56.1 | element 1, asphere |
| 2 | -12.658 | 0.082 | air | asphere |
| 3 | 1.578 | 0.342 | 1.651 / 21.5 | element 2, asphere |
| 4 | 1.601 | 0.139 | air | asphere |
| 5 | infinity | 0.03 | air | stop |
| 6 | -11.979 | 0.587 | 1.545 / 56.1 | element 3, asphere |
| 7 | -0.965 | 0.03 | air | asphere |
| 8 | -234.267 | 0.25 | 1.651 / 21.5 | element 4, asphere |
| 9 | 2.202 | 0.232 | air | asphere |
| 10 | -3.887 | 0.849 | 1.545 / 56.1 | element 5, asphere |
| 11 | -0.759 | 0.164 | air | asphere |
| 12 | 1.791 | 0.368 | 1.554 / 41.3 | element 6, asphere |
| 13 | 0.589 | 0.379 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.338 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.01e+26 | 8.86E-02 | -3.9E-02 | 1.35E-02 | -1.29E-03 | -1.4E-03 | 4.51E-04 |
| 2 | -1.33e+28 | 3.53E-03 | -7.12E-03 | 5.38E-03 | 1.67E-04 | -1.85E-03 | 9.77E-04 |
| 3 | -1.78 | -1.67E-01 | -1.61E-01 | 2.81E-01 | -8.02E-02 | 1.29E-01 | -1.63E-01 |
| 4 | 4.32 | -2.49E-01 | -5.04E-01 | 1.02E+00 | -1.06E+00 | -3.42E+00 | -8.51E-01 |
| 6 | 99 | -8.15E-02 | -5.27E-01 | 1.15E+00 | -4.14E+00 | -1.14E-01 | 0 |
| 7 | -3.97 | -6.64E-02 | -1.21E+00 | 2.58E+00 | -2.49E+00 | -1.7E+00 | 1.74E+00 |
| 8 | 99 | -2.65E-02 | -4.3E-01 | 9.76E-01 | -7.57E-01 | -2.22E-01 | 4.26E-01 |
| 9 | -37.7 | -4.3E-02 | 1.48E-02 | 3.15E-02 | 4.28E-03 | -5.38E-03 | -6.53E-03 |
| 10 | 1.96 | 9.89E-03 | 1.79E-03 | -4.16E-02 | 2.09E-01 | -1.37E-01 | 2.01E-02 |
| 11 | -0.65 | 4.19E-01 | -3.4E-01 | 2.23E-01 | 1.1E-02 | -4.82E-02 | 2.77E-02 |
| 12 | -36.2 | -1.51E-01 | 1.91E-02 | 8.08E-03 | 7.71E-04 | -6.72E-04 | 2.56E-05 |
| 13 | -4.22 | -1.36E-01 | 7.47E-02 | -2.94E-02 | 5.7E-03 | -3.73E-04 | -7.96E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.08 | mm | 0.00832 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has a last row "IMG" with 0.050 mm. It belongs to the image space: the picture is sharp
  at 0.288 + 0.050 mm behind the filter.
- The table has a last row "IMG" with 0.047 mm. It belongs to the image space: the picture is sharp
  at 0.303 + 0.047 mm behind the filter.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
