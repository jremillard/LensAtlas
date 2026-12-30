# Miniature camera lens, 6 elements, 2.95 mm

- lens: US11586015B2/embodiment-3
- source: US11586015B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.95
- f_number: not given
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and
electronic device comprising same". It has 6 elements and 11 aspheric surfaces. The focal length is
2.95 mm, with a half field of 39.9 degrees.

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
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.6504 / 21.47 | element 1, asphere |
| 2 | 23.652 | 0.025 | air | asphere |
| 3 | 1.9 | 0.664 | 1.54401 / 55.91 | element 2, asphere |
| 4 | -2.8 | 0.025 | air | asphere |
| 5 | 2.819 | 0.21 | 1.6504 / 21.47 | element 3, asphere |
| 6 | 1.269 | 0.424 | air | asphere |
| 7 | 37.501 | 0.301 | 1.61444 / 25.94 | element 4, asphere |
| 8 | 21.478 | 0.159 | air | asphere |
| 9 | -6.593 | 0.489 | 1.54401 / 55.91 | element 5 |
| 10 | -1.065 | 0.301 | air | asphere |
| 11 | 2.461 | 0.34 | 1.5348 / 55.71 | element 6, asphere |
| 12 | 0.775 | 0.412 | air | asphere |
| 13 | infinity | 0.11 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -1.594326E-01 | 1.02029578E-01 |
| 2 | 0 | -7.0480677E-01 | 3.379425192E+00 |
| 3 | -4.79165607 | -5.8338622E-01 | 3.897588112E+00 |
| 4 | 2.343010519 | 1.12268061E-01 | -1.01693249E+00 |
| 5 | -98.9449255 | 2.29483454E-01 | -2.44622768E+00 |
| 6 | -3.19764536 | -2.6462945E-01 | 7.08083997E-01 |
| 7 | 0 | -1.8326551E-01 | 0 |
| 8 | -1.76527296 | -2.1246482E-01 | 0 |
| 10 | -6.38794849 | -2.5726278E-01 | 0 |
| 11 | -1.6583674 | -4.5671332E-01 | 0 |
| 12 | -3.83009592 | -2.5625008E-01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.95 | mm | 0.0118 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
