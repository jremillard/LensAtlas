# Miniature camera lens, 6 elements, 2.09 mm, f/2.05

- lens: US9817215B2/table-5
- source: US9817215B2
- example: Table 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.09
- f_number: 2.05
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens system
and photographing apparatus including the same". It has 6 elements and 12 aspheric surfaces. The
focal length is 2.09 mm at f/2.05, with a half field of 45 degrees.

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
| 1 | -16.39 | 0.359 | 1.539 / 55.9 | element 1, asphere |
| 2 | -13.316 | 0.056 | air | asphere |
| 3 | 1.434 | 0.375 | 1.63 / 23.6 | element 2, asphere |
| 4 | 1.349 | 0.188 | air | asphere |
| 5 | infinity | -0.001 | air | stop |
| 6 | 5.339 | 0.432 | 1.545 / 56.1 | element 3, asphere |
| 7 | -2.049 | 0.088 | air | asphere |
| 8 | -4.998 | 0.2 | 1.651 / 21.5 | element 4, asphere |
| 9 | 14.945 | 0.224 | air | asphere |
| 10 | -6.532 | 0.608 | 1.545 / 56.1 | element 5, asphere |
| 11 | -0.718 | 0.162 | air | asphere |
| 12 | 10.812 | 0.544 | 1.535 / 55.8 | element 6, asphere |
| 13 | 0.806 | 0.301 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.404 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2450 | 1.83E-01 | -9.63E-02 | 4.66E-02 | -6.13E-03 | -2.87E-03 | -1.75E-03 |
| 2 | -3730 | 1.64E-01 | -1.23E-01 | 2.35E-02 | 9.86E-02 | -1.4E-01 | 5.59E-02 |
| 3 | 1.5 | -2.08E-01 | -4.61E-01 | 9.87E-01 | -1.04E+00 | 4.1E-01 | 1.35E-01 |
| 4 | 4.46 | -4.31E-01 | -3.73E-01 | 1.04E+00 | -2.78E+00 | -3.42E+00 | -8.51E-01 |
| 6 | -17.1 | -1.48E-01 | 2.24E-01 | -3.01E+00 | 5.9E+00 | -1.14E-01 | -7.77E-10 |
| 7 | 7.76 | -5.19E-01 | -1.47E-02 | 1.04E+00 | -7.68E-01 | -1.7E+00 | 1.74E+00 |
| 8 | 39.5 | -8.06E-01 | 1.65E-01 | 2.68E+00 | -2.5E+00 | -2.12E-01 | 4.26E-01 |
| 9 | -467 | -4.14E-01 | 3.05E-01 | 3.02E-01 | -5.61E-01 | 1.05E-01 | 2.2E-01 |
| 10 | -50.1 | -4.99E-02 | -6.61E-02 | 8.5E-03 | 1.47E-01 | -2.37E-01 | 9.22E-02 |
| 11 | -0.773 | 4.43E-01 | -4.35E-01 | 3.46E-01 | 2.59E-02 | -6.03E-02 | -5.04E-03 |
| 12 | -232000 | -1.52E-01 | 6.99E-02 | -5.13E-03 | -6.54E-04 | -4.49E-04 | 9.96E-05 |
| 13 | -5.77 | -1.2E-01 | 6.74E-02 | -2.91E-02 | 6.41E-03 | -5.68E-04 | 5.92E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.09 | mm | 0.00836 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has a last row "IMG" with 0.059 mm. It belongs to the image space: the picture is sharp
  at 0.345 + 0.059 mm behind the filter.
- The table has a last row "IMG" with 0.047 mm. It belongs to the image space: the picture is sharp
  at 0.303 + 0.047 mm behind the filter.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
