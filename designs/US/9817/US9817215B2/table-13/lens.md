# Miniature camera lens, 6 elements, 2.07 mm, f/1.95

- lens: US9817215B2/table-13
- source: US9817215B2
- example: Table 13, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.07
- f_number: 1.95
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens system
and photographing apparatus including the same". It has 6 elements and 12 aspheric surfaces. The
focal length is 2.07 mm at f/1.95, with a half field of 45 degrees.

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
| 1 | -9.185 | 0.355 | 1.545 / 56.1 | element 1, asphere |
| 2 | -9.653 | 0.13 | air | asphere |
| 3 | 1.553 | 0.304 | 1.545 / 56.1 | element 2, asphere |
| 4 | 1.887 | 0.098 | air | asphere |
| 5 | infinity | 0.108 | air | stop |
| 6 | 6.13 | 0.399 | 1.545 / 56.1 | element 3, asphere |
| 7 | -1.808 | 0.058 | air | asphere |
| 8 | -6.457 | 0.2 | 1.651 / 21.5 | element 4, asphere |
| 9 | 3.258 | 0.304 | air | asphere |
| 10 | 35.669 | 0.661 | 1.545 / 56.1 | element 5, asphere |
| 11 | -0.765 | 0.274 | air | asphere |
| 12 | 4.044 | 0.34 | 1.535 / 55.8 | element 6, asphere |
| 13 | 0.678 | 0.318 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.361 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -403 | 1.43E-01 | -6.72E-02 | 2.65E-02 | -1.44E-02 | -3.19E-03 | 1.8E-04 |
| 2 | -1250 | 1.98E-01 | -1.22E-01 | -3.43E-02 | 6.65E-02 | -1.25E-01 | 8.46E-02 |
| 3 | 3.02 | -1.64E-01 | -5.63E-01 | 4.92E-01 | -3.58E-01 | 6.61E-01 | -5.12E-01 |
| 4 | 9.3 | -4.21E-01 | -6.86E-01 | 2.04E+00 | -3.54E+00 | -3.42E+00 | -8.51E-01 |
| 6 | -24 | -1.39E-01 | -3.26E-01 | -9.89E-01 | 4.79E+00 | -1.14E-01 | 1.68E-08 |
| 7 | -31.8 | -4.73E-01 | -4.54E-01 | 6.54E-01 | 1.17E+00 | -1.7E+00 | 1.74E+00 |
| 8 | 69.8 | -5.48E-02 | -1.69E+00 | 4.36E+00 | -2.62E+00 | -6.61E-01 | 4.26E-01 |
| 9 | 0 | -2.67E-01 | -1.21E-01 | 8.71E-01 | -1.34E+00 | 1.13E+00 | -4.29E-01 |
| 10 | 0 | -1.82E-02 | 2.91E-03 | -4.27E-02 | 9.08E-02 | -7.67E-02 | 2.2E-02 |
| 11 | -0.805 | 4.55E-01 | -4.33E-01 | 3.39E-01 | -3.89E-02 | -4.19E-02 | 7.39E-03 |
| 12 | -2020 | -1.46E-01 | 4.01E-02 | 8.31E-03 | -2.34E-03 | -6.06E-04 | 1.67E-04 |
| 13 | -5.23 | -1.18E-01 | 6.6E-02 | -2.96E-02 | 7.81E-03 | -1.07E-03 | 6.13E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.07 | mm | 0.00828 | printed | lens table of Table 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The row "IMG" of the table has 0.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
