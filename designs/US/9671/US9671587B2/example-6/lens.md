# Miniature camera lens, 4 elements, 3.16 mm, f/2.3

- lens: US9671587B2/example-6
- source: US9671587B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.16
- f_number: 2.3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens composed of five optical
elements". It has 4 elements and 10 aspheric surfaces. The focal length is 3.16 mm at f/2.3.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air |  |
| 2 | 1.299 | 0.558 | 1.544 / 55.57 | element 1, asphere |
| 3 | -13.889 | 0.02 | air | asphere |
| 4 | -13.824 | 0.251 | 1.635 / 23.91 | element 2, asphere |
| 5 | 4.239 | 0.607 | air | asphere |
| 6 | -1.105 | 0.378 | 1.544 / 55.57 | element 3, asphere |
| 7 | -0.803 | 0.02 | air | asphere |
| 8 | infinity | 0.412 | 1.535 / 56.16 | asphere |
| 9 | infinity | 0.353 | air | asphere |
| 10 | 8.717 | 0.221 | 1.535 / 56.16 | element 4, asphere |
| 11 | 1.32 | 0.22 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.502 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0358 | -4.195E-02 | 2.76E-02 | -2.923E-01 | -1.964E-03 | 6.8E-01 | -1.631E+00 | -7.621E-02 |
| 3 | 0 | -3.151E-01 | 9.279E-01 | -3.84E+00 | 6.899E+00 | -6.215E+00 | 2.06E+00 | 0 |
| 4 | 0 | -1.069E-01 | 1.073E+00 | -4.374E+00 | 8.096E+00 | -7.253E+00 | 3.012E+00 | 0 |
| 5 | 13.74 | 2.013E-01 | 2.598E-01 | -8.222E-01 | 1.373E+00 | -1.23E+00 | 7.572E-01 | 0 |
| 6 | -0.8947 | -5.752E-02 | -5.192E-02 | 4.144E-01 | -6.168E-02 | -2.396E-01 | 0 | 0 |
| 7 | -2.58 | -2.408E-01 | 1.283E-01 | -5.707E-04 | 9.727E-02 | 1.726E-02 | -6.316E-02 | 0 |
| 8 | 0 | 2.696E-02 | -1.201E-01 | 7.478E-02 | -5.149E-02 | 0 | 0 | 0 |
| 9 | 0 | -4.295E-02 | -1.95E-02 | -6.76E-04 | -2.919E-03 | 0 | 0 | 0 |
| 10 | 0 | -2.37E-01 | 7.941E-02 | 1.147E-02 | -9.529E-03 | 1.205E-03 | 0 | 0 |
| 11 | -6.674 | -1.81E-01 | 9.385E-02 | -3.701E-02 | 1.094E-02 | -1.899E-03 | 1.301E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.16 | mm | 0.0126 | printed | lens table of Example 6 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.86 | mm | 0.006 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
