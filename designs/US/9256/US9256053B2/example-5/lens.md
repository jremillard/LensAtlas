# Miniature camera lens, 5 elements, 4.223 mm

- lens: US9256053B2/example-5
- source: US9256053B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.223
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 4.223
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.20773 | 0.594 | 1.5434 / 56.04 | element 1, asphere |
| 2 | -11.58874 | 0.029 | air | asphere |
| 3 | -10.67454 | 0.2 | 1.63551 / 23.9 | element 2, asphere |
| 4 | 4.42919 | 0.066 | air | asphere |
| 5 | infinity | 0.332 | air | stop |
| 6 | -2.70699 | 0.651 | 1.63551 / 23.9 | element 3, asphere |
| 7 | -3.10098 | 0.353 | air | asphere |
| 8 | -1.60063 | 0.441 | 1.5434 / 56.04 | element 4, asphere |
| 9 | -1.59271 | 0.727 | air | asphere |
| 10 | -8.64197 | 0.266 | 1.5434 / 56.04 | element 5, asphere |
| 11 | 2.3898 | 0.3 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.5834651 | 3.2547709E-01 | -2.0038066E-01 | 1.7493514E-01 | 2.889443E-03 | -4.0472185E-02 | -1.4123772E-02 |
| 2 | -10.9999999 | 1.155631E-01 | -1.1800061E-01 | 1.9502211E-01 | -2.1917177E-01 | 5.4276034E-02 | 7.2448688E-02 |
| 3 | 9.000009 | 1.0214117E-01 | 8.6334344E-03 | 1.6781966E-01 | -7.2170034E-01 | 1.1090218E+00 | -4.7040018E-01 |
| 4 | 5.1462571 | 5.0384416E-02 | 8.607451E-02 | 1.1535305E-01 | -2.2448733E-01 | 4.2795655E-01 | -1.1980721E-01 |
| 6 | -8.4688161 | -6.0924783E-02 | -3.4808301E-01 | 1.0017378E+00 | -1.1765243E+00 | 1.2545861E-01 | 0 |
| 7 | 6.7141057 | 8.5525493E-02 | -5.8922931E-02 | 1.4628487E-01 | -4.6052648E-02 | 1.0151858E-02 | 0 |
| 8 | -9.668081 | -7.0454064E-02 | 3.293156E-02 | -1.9684875E-01 | 2.156418E-01 | -1.1221968E-01 | 1.7341508E-02 |
| 9 | -9.0555481 | -5.2378276E-03 | 2.3116142E-02 | -6.8410034E-02 | 4.1478876E-02 | -1.0538487E-02 | 2.2582234E-04 |
| 10 | -11.000009 | 2.321345E-03 | -4.05356E-02 | 3.2813761E-02 | -1.1722602E-02 | 1.8878066E-03 | -1.1159067E-04 |
| 11 | -11.000009 | -7.520522E-02 | 3.5005779E-02 | -1.4644382E-02 | 4.0560402E-03 | -6.5349175E-04 | 4.1551653E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.223 | mm | 0.0169 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
