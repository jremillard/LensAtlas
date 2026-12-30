# Miniature camera lens, 6 elements, 2.12 mm, f/2.03

- lens: US9817215B2/table-3
- source: US9817215B2
- example: Table 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.12
- f_number: 2.03
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens system
and photographing apparatus including the same". It has 6 elements and 12 aspheric surfaces. The
focal length is 2.12 mm at f/2.03, with a half field of 45 degrees.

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
| 1 | -18.891 | 0.54 | 1.54 / 55.9 | element 1, asphere |
| 2 | -13.074 | 0.03 | air | asphere |
| 3 | 1.388 | 0.342 | 1.636 / 23.9 | element 2, asphere |
| 4 | 1.358 | 0.135 | air | asphere |
| 5 | infinity | 0.004 | air | stop |
| 6 | 9.789 | 0.449 | 1.545 / 56.1 | element 3, asphere |
| 7 | -1.592 | 0.03 | air | asphere |
| 8 | -4.736 | 0.242 | 1.64 / 23.5 | element 4, asphere |
| 9 | 4.51 | 0.21 | air | asphere |
| 10 | -26.303 | 0.767 | 1.545 / 56.1 | element 5, asphere |
| 11 | -0.818 | 0.364 | air | asphere |
| 12 | 2.191 | 0.305 | 1.553 / 42.6 | element 6, asphere |
| 13 | 0.677 | 0.322 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1e+10 | 1.3E-01 | -7.72E-02 | 2.41E-02 | 9.48E-05 | -4.45E-05 | -1.09E-03 |
| 2 | -1e+10 | 5.4E-02 | -6.52E-02 | 4.26E-02 | 7.63E-02 | -5.5E-02 | -7.25E-03 |
| 3 | 1.01 | -3.09E-01 | -1.72E-01 | 7.81E-01 | -6.93E-01 | 7.38E-01 | 2.54E-08 |
| 4 | 5.07 | -4.4E-01 | -8.32E-01 | 3.53E+00 | -8.63E+00 | -3.42E+00 | -8.51E-01 |
| 6 | -28.2 | -8.85E-02 | 2.83E-01 | -4.22E+00 | 1.23E+01 | -1.14E-01 | 1.94E-10 |
| 7 | -1.04 | -1.13E-01 | -1.08E+00 | 2.4E+00 | -3.18E+00 | -1.7E+00 | 1.74E+00 |
| 8 | 39.9 | -2.65E-01 | -3.12E-01 | 1.52E+00 | -6.27E-01 | -2.12E-01 | 4.26E-01 |
| 9 | -97.1 | -1.4E-01 | -2.57E-02 | 7.9E-02 | 7.04E-02 | 5.14E-02 | 3.4E-02 |
| 10 | -27 | 2.56E-02 | 3.55E-02 | -1.29E-01 | 1.19E-01 | -7.33E-02 | 2.15E-02 |
| 11 | -0.747 | 3.16E-01 | -2.57E-01 | 2.69E-01 | -8.21E-03 | -8.18E-02 | 2.16E-02 |
| 12 | -58.5 | -1.86E-01 | 6.26E-02 | 3.17E-03 | -1.44E-03 | -7.97E-04 | 1.62E-04 |
| 13 | -4.58 | -1.44E-01 | 8.05E-02 | -3.16E-02 | 6.37E-03 | -3.96E-04 | -1.78E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.12 | mm | 0.00848 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has a last row "IMG" with 0.070 mm. It belongs to the image space: the picture is sharp
  at 0.33 + 0.070 mm behind the filter.
- The table has a last row "IMG" with 0.047 mm. It belongs to the image space: the picture is sharp
  at 0.303 + 0.047 mm behind the filter.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
