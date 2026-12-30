# Camera lens, 4 elements, 1 mm

- lens: US8625210B2/table-1
- source: US8625210B2
- example: Table 1, in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Himax Technologies Limited from the patent "Micro-lens module". It has 4 elements
and 4 aspheric surfaces. The focal length is 1 mm.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.128 | 0.0563 | 1.52 / 50 | element 1, asphere |
| 2 | infinity | 0.2567 | 1.51 / 70 |  |
| 3 | infinity | 0.1815 | 1.52 / 50 | element 2 |
| 4 | -0.513 | 0.0428 | air | asphere |
| 5 | 1.471 | 0.1155 | 1.52 / 50 | element 3, asphere |
| 6 | infinity | 0.2567 | 1.51 / 70 |  |
| 7 | infinity | 0.0599 | 1.52 / 50 | element 4 |
| 8 | 1.071 | 0.3 | air | asphere |
| 9 | infinity | 0.4 | 1.5168 / 64.17 |  |
| 10 | infinity | 0.061 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.6132567E+00 | 7.309426E+01 | -3.0414389E+03 | 3.7217507E+04 | 1.1442817E+03 | -3.5870147E+03 | 2.2890705E+05 |
| 4 | -13.60203 | -9.6468524E+00 | 1.2687827E+02 | -1.7312702E+03 | 1.296931E+04 | 2.3965052E+03 | -7.3776844E+05 | 3.4177326E+06 |
| 5 | -49.9946 | 4.1097678E+00 | -6.4356174E+01 | 5.9694837E+02 | -1.9810921E+03 | -1.1973786E+04 | 1.1519588E+05 | -2.5236383E+05 |
| 8 | 1.095574 | 1.859126E+00 | -1.9888752E+01 | 1.3355797E+02 | -3.9874397E+02 | -4.8014211E+02 | 5.8633082E+03 | -9.9728141E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
