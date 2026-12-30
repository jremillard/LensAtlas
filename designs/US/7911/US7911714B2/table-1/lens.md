# Camera lens, 8 elements

- lens: US7911714B2/table-1
- source: US7911714B2
- example: Table 1, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.67
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus using
imaging lens". It has 8 elements and 8 aspheric surfaces. The focal length is 3.67 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 2.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.64 | 0.2 | 1.48 / 60 | element 1, asphere |
| 2 | infinity | 0.25 | 1.5231 / 54.5 |  |
| 3 | infinity | 0.15 | 1.48 / 60 | element 2 |
| 4 | -2.06 | 0.08 | air | asphere |
| 5 | -17.2 | 0.03 | 1.58 / 34 | element 3, asphere |
| 6 | infinity | 0.25 | 1.5231 / 54.5 |  |
| 7 | infinity | 0.03 | 1.58 / 34 | element 4 |
| 8 | 1.37 | 0.31 | air | asphere |
| 9 | 3.7 | 0.09 | 1.48 / 60 | element 5, asphere |
| 10 | infinity | 0.79 | 1.5231 / 54.5 |  |
| 11 | infinity | 0.14 | 1.48 / 60 | element 6 |
| 12 | -3.57 | 0.59 | air | asphere |
| 13 | 4.92 | 0.03 | 1.48 / 60 | element 7, asphere |
| 14 | infinity | 0.25 | 1.5231 / 54.5 |  |
| 15 | infinity | 0.39 | 1.48 / 60 | element 8 |
| 16 | 1.23 | 0.4 | air | asphere |
| 17 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 18 | infinity | 0.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -13.3 | 3.19E-01 | 6.97E-02 | -1.1E-01 | -1.23E+00 | -5.73E-01 | 5.59E+00 | -4.36E+00 |
| 4 | -24.2 | -2.84E-02 | 1.05E-01 | -2.18E-03 | -2.96E-01 | -9.45E-02 | 2.38E-01 | 1E-01 |
| 5 | -15.1 | 1.07E-01 | -3.92E-01 | 4.46E-01 | 7.17E-02 | -8.54E-01 | 5.01E-01 | 2.74E-01 |
| 8 | -10.94 | 2.24E-01 | -4.43E-01 | 2.32E-01 | 2.8E-01 | -2.17E-01 | -4.88E-01 | 4.94E-01 |
| 9 | -54.1 | 1.94E-02 | 6.36E-02 | -8.54E-02 | -9.53E-02 | 9.45E-02 | 1.95E-01 | -2.17E-01 |
| 12 | 1 | -7.68E-02 | 6.8E-02 | -1.86E-02 | 2.18E-02 | 4.36E-02 | 2.37E-02 | -3.57E-02 |
| 13 | 5.86 | -4.09E-01 | 3.61E-02 | 6.59E-02 | 6.84E-02 | -1.88E-02 | -6.09E-03 | -1.45E-03 |
| 16 | -1.821 | -4.48E-01 | 3.64E-01 | -7.46E-02 | -3.87E-02 | 9.35E-03 | 7.95E-03 | -2.6E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.12 | mm | 0.073 | printed | last thickness of the lens table in text.md |
| f | focal length |  | 3.67 | mm | 0.048 | printed | table 3 in text.md |
| f_g1 | focal length of surfaces 1 to 4 |  | 2.00 | mm | 0.02 | printed | table 3 in text.md |
| f_g2 | focal length of surfaces 5 to 8 |  | -2.16 | mm | 0.02 | printed | table 3 in text.md |
| f_g3 | focal length of surfaces 9 to 12 |  | 3.95 | mm | 0.02 | printed | table 3 in text.md |
| f_g4 | focal length of surfaces 13 to 16 |  | -3.60 | mm | 0.0365 | printed | table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the diaphragm between the first resin lens and its glass plate (text, first lens
  group). The thin filter next to it is left out in the table of the patent.
- The patent prints K + 1: with the printed numbers less one the rays meet within 0.003 mm over a
  half field of 30 degrees, with the printed numbers themselves within 0.04 mm.
- The table was read by a program and not by a person. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
