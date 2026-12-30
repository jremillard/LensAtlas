# Miniature camera lens, 3 elements, 2.14 mm, f/2.65

- lens: US8786964B2/embodiment-2
- source: US8786964B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.14
- f_number: 2.65
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing lens assembly".
It has 3 elements and 6 aspheric surfaces. The focal length is 2.14 mm at f/2.65, with a half field
of 33 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.117 | air | stop |
| 2 | 0.676 | 0.368 | 1.544 / 55.9 | element 1, asphere |
| 3 | 5.411 | 0.122 | air | asphere |
| 4 | -2.217 | 0.22 | 1.64 / 23.3 | element 2, asphere |
| 5 | 96.805 | 0.238 | air | asphere |
| 6 | -30.371 | 0.969 | 1.544 / 55.9 | element 3, asphere |
| 7 | 3.357 | 0.2 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.162 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.15615 | -2.0028E-01 | 3.8179E+00 | -1.9847E+01 | 3.5493E+01 | -3.1247E-02 | 0 | 0 |
| 3 | -18.101 | -1.6072E-01 | -3.0701E-01 | 1.3662E+01 | -1.3531E+02 | 7.743E-07 | 0 | 0 |
| 4 | -22.14 | -3.4201E-01 | -2.8057E-01 | -5.49E+00 | 2.176E+02 | -1.5344E+03 | 0 | 0 |
| 5 | -1 | 2.0123E-01 | 2.7838E+00 | 2.1356E+00 | 2.3746E+00 | 1.2727E+01 | 0 | 0 |
| 6 | -1 | -9.4437E-01 | 4.6796E-01 | 1.1922E+00 | -6.0782E+00 | -5.2099E+01 | 1.0857E+02 | 1.8359E+02 |
| 7 | -3.0247 | -2.2536E-01 | 8.1289E-02 | -1.7465E-01 | 1.0234E-01 | -5.3963E-03 | -4.3192E-02 | 1.8571E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.14 | mm | 0.00856 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
