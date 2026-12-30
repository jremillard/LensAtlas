# Miniature camera lens, 6 elements, 2.95 mm

- lens: US11586015B2/embodiment-4
- source: US11586015B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.95
- f_number: not given
- half_field_deg: 39.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and
electronic device comprising same". It has 6 elements and 11 aspheric surfaces. The focal length is
2.95 mm, with a half field of 39.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 39.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.63915 / 23.51 | element 1, asphere |
| 2 | 28.954 | 0.025 | air | asphere |
| 3 | 1.991 | 0.712 | 1.54401 / 55.91 | element 2, asphere |
| 4 | -2.552 | 0.025 | air | asphere |
| 5 | 2.801 | 0.21 | 1.6504 / 21.47 | element 3, asphere |
| 6 | 1.255 | 0.407 | air | asphere |
| 7 | -59.51 | 0.31 | 1.61444 / 25.94 | element 4, asphere |
| 8 | -90.996 | 0.148 | air | asphere |
| 9 | -8.649 | 0.49 | 1.54401 / 59.91 | element 5 |
| 10 | -1.044 | 0.238 | air | asphere |
| 11 | 3.142 | 0.35 | 1.54401 / 59.91 | element 6, asphere |
| 12 | 0.783 | 0.366 | air | asphere |
| 13 | infinity | 0.11 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -1.598326E-01 | 1.02029578E-01 |
| 2 | 0 | -6.369551E-01 | 2.866953139E+00 |
| 3 | -4.40393732 | -5.1204374E-01 | 3.219909192E+00 |
| 4 | 1.914217105 | 1.45638498E-01 | -1.43923065E+00 |
| 5 | -98.9999673 | 2.61030153E-01 | -3.03293916E+00 |
| 6 | -3.54935318 | -2.172608E-01 | 3.53208769E-01 |
| 7 | 0 | -7.978167E-02 | 8.664815E-02 |
| 8 | -1.76527394 | -1.3828067E-01 | 7.5783532E-02 |
| 10 | -6.57207129 | -2.5336227E-01 | 5.5021389E-01 |
| 11 | -0.88730176 | -4.8623482E-01 | 4.93955505E-01 |
| 12 | -4.49100937 | -2.4052702E-01 | 2.4531222E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.95 | mm | 0.0118 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
