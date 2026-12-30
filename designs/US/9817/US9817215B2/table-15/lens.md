# Miniature camera lens, 6 elements, 1.91 mm, f/1.89

- lens: US9817215B2/table-15
- source: US9817215B2
- example: Table 15, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.91
- f_number: 1.89
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens system
and photographing apparatus including the same". It has 6 elements and 12 aspheric surfaces. The
focal length is 1.91 mm at f/1.89, with a half field of 47.5 degrees.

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
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.655 | 0.425 | 1.545 / 56.1 | element 1, asphere |
| 2 | -5.139 | 0.137 | air | asphere |
| 3 | 1.507 | 0.266 | 1.545 / 56.1 | element 2, asphere |
| 4 | 1.788 | 0.084 | air | asphere |
| 5 | infinity | 0.134 | air | stop |
| 6 | 5.339 | 0.46 | 1.545 / 56.1 | element 3, asphere |
| 7 | -1.785 | 0.058 | air | asphere |
| 8 | -6.327 | 0.2 | 1.651 / 21.5 | element 4, asphere |
| 9 | 3.26 | 0.184 | air | asphere |
| 10 | 23.234 | 0.678 | 1.545 / 56.1 | element 5, asphere |
| 11 | -0.747 | 0.237 | air | asphere |
| 12 | 7.397 | 0.396 | 1.535 / 55.8 | element 6, asphere |
| 13 | 0.769 | 0.294 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.353 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -81.2 | 1.38E-01 | -6.64E-02 | 3.08E-02 | -1.04E-02 | -9.79E-04 | 6.91E-04 |
| 2 | -292 | 2.05E-01 | -1.33E-01 | -2.65E-02 | 8.93E-02 | -1.11E-01 | 6.43E-02 |
| 3 | 2.78 | -1.34E-01 | -7.59E-01 | 3.88E-01 | -8.16E-02 | 6.61E-01 | -5.12E-01 |
| 4 | 8.49 | -4.11E-01 | -6.98E-01 | 1.86E+00 | -4.65E+00 | -3.42E+00 | -8.51E-01 |
| 6 | 26 | -1.14E-01 | -1.02E-01 | -1.23E+00 | 3.53E+00 | -1.14E-01 | 1.7E-08 |
| 7 | -30.4 | -5.78E-01 | -3.72E-01 | 7.36E-01 | 4.81E-01 | -1.7E+00 | 1.74E+00 |
| 8 | 67.4 | -1.59E-01 | -1.74E+00 | 4.32E+00 | -2.35E+00 | -6.61E-01 | 4.26E-01 |
| 9 | 0 | -2.8E-01 | -1.33E-01 | 8.97E-01 | -1.33E+00 | 1.12E+00 | -3.86E-01 |
| 10 | -98.2 | -6.88E-02 | 3.17E-02 | -6.88E-02 | 6.43E-02 | -7.76E-02 | 4.63E-02 |
| 11 | -0.765 | 4.57E-01 | -4.63E-01 | 4.08E-01 | -7.57E-02 | -3.9E-02 | 1.04E-02 |
| 12 | -35400 | -1.5E-01 | 4.74E-02 | 5.49E-03 | -1.78E-03 | -5.54E-04 | 1.21E-04 |
| 13 | -5.23 | -1.28E-01 | 7.58E-02 | -3.51E-02 | 9.47E-03 | -1.33E-03 | 7.85E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.91 | mm | 0.00764 | printed | lens table of Table 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has a last row "IMG" with 0.058 mm. It belongs to the image space: the picture is sharp
  at 0.295 + 0.058 mm behind the filter.
- The table has a last row "IMG" with 0.047 mm. It belongs to the image space: the picture is sharp
  at 0.303 + 0.047 mm behind the filter.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
