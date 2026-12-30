# Projection lens, 4 elements, 1.7 mm

- lens: US11385441B2/table-13
- source: US11385441B2
- example: Table 13, in text.md
- type: projection lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.7
- f_number: not given
- half_field_deg: 45.4
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Projection lens assembly". It
has 4 elements and 8 aspheric surfaces. The focal length is 1.7 mm, with a half field of 45.4
degrees.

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
- Half field: 45.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.8778 | 0.2651 | 1.62 / 23.5 | element 1, asphere |
| 2 | 1.292 | 0.2754 | air | asphere |
| 3 | -1.1142 | 0.5239 | 1.53 / 55.8 | element 2, asphere |
| 4 | -0.5042 | 0.4518 | air | asphere |
| 5 | -0.4792 | 0.676 | 1.62 / 23.5 | element 3, asphere |
| 6 | -0.7208 | 0.03 | air | asphere |
| 7 | 1.1466 | 0.4123 | 1.53 / 55.8 | element 4, asphere |
| 8 | 1.01 | 0.3455 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.0001 | 5.0519E-01 | -8.6079E+00 | 1.8062E+02 | -7.245E+02 | -1.3482E+04 | 1.5082E+05 | -4.3927E+05 |
| 2 | 1.1798 | -9.8834E-03 | 5.8792E+00 | -7.5804E+01 | 5.7759E+02 | -1.9467E+03 | 2.159E+03 | 0 |
| 3 | 3.776 | -3.1328E-01 | -2.9784E+01 | 5.4264E+02 | -5.5215E+03 | 2.9905E+04 | -8.1677E+04 | 9.0278E+04 |
| 4 | -0.5883 | -9.1581E-02 | 7.0852E+00 | -9.6316E+01 | 6.3912E+02 | -2.2428E+03 | 3.9412E+03 | -2.6493E+03 |
| 5 | -2.5853 | -3.7945E-01 | -1.0358E+00 | 6.5023E+00 | -1.0028E+01 | 7.1498E+00 | -2.4795E+00 | 3.4191E-01 |
| 6 | -0.7948 | -1.1307E+00 | 4.5723E+00 | -1.024E+01 | 1.3165E+01 | -9.0007E+00 | 3.0486E+00 | -4.0225E-01 |
| 7 | -32.5486 | -1.5099E+00 | 1.949E+00 | -9.7984E-01 | 6.4954E-02 | 1.5081E-01 | -6.3254E-02 | 8.1228E-03 |
| 8 | -25.6013 | -4.852E-01 | 2.9035E-02 | 4.0341E-01 | -4.0887E-01 | 1.9901E-01 | -4.8124E-02 | 4.5537E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.7 | mm | 0.051 | printed | lens table of Table 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
