# Miniature camera lens, 4 elements, 1.06 mm, f/2.07

- lens: US11333843B2/embodiment-1
- source: US11333843B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.04
- f_number: 2.07
- half_field_deg: 37.84
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Four-piece dual waveband
optical lens system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.04 mm at
f/2.07, with a half field of 37.84 degrees.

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
- Half field: 37.845 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.014 | air | stop |
| 2 | 0.787 | 0.294 | 1.54 / 56 | element 1, asphere |
| 3 | -0.919 | 0.1 | air | asphere |
| 4 | -0.307 | 0.16 | 1.64 / 22.46 | element 2, asphere |
| 5 | -0.575 | 0.02 | air | asphere |
| 6 | -5.621 | 0.176 | 1.54 / 56 | element 3, asphere |
| 7 | -0.506 | 0.021 | air | asphere |
| 8 | 0.643 | 0.15 | 1.64 / 22.46 | element 4, asphere |
| 9 | 0.351 | 0.357 | air | asphere |
| 10 | infinity | 0.145 | 1.52 / 64.2 |  |
| 11 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -14.879 | 2.0739E+00 | -3.3903E+01 | 3.7044E+02 | -9.0872E+03 | 7.0957E+04 | -3.8602E+05 | 6.0892E+05 |
| 3 | 4.0589 | -4.7131E+00 | 3.6635E+01 | -1.0407E+03 | 1.3786E+04 | -8.5787E+04 | 2.1159E+05 | -3.2749E+04 |
| 4 | -0.62519 | -4.0068E+00 | 1.418E+02 | -1.6709E+03 | 1.6003E+04 | -7.7506E+04 | 1.937E+05 | -2.1507E+05 |
| 5 | -0.051561 | -4.5455E+00 | 1.1598E+02 | -1.2881E+03 | 8.8162E+03 | -3.2984E+04 | 5.7657E+04 | 1.162E+04 |
| 6 | 53.334 | 2.5962E+00 | -1.6608E+01 | 1.3708E+02 | -4.6919E+03 | 5.2351E+04 | -2.6923E+05 | 5.447E+05 |
| 7 | -9.0676 | 5.3604E+00 | -8.0288E+01 | 8.3745E+02 | -5.0435E+03 | 1.4232E+04 | -4.2973E+03 | -3.9531E+04 |
| 8 | -11.31 | -1.517E-02 | -7.5712E+01 | 8.655E+02 | -4.7892E+03 | 1.3252E+04 | -1.2707E+04 | -8.1295E+03 |
| 9 | -4.8111 | -3.9882E+00 | 1.6202E+01 | -4.144E+01 | 3.257E+01 | 7.1844E+01 | -1.369E+02 | -2.438E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.04 | mm | 0.0214 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal length is 1.057 mm, 1.6 % above the printed 1.04 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
