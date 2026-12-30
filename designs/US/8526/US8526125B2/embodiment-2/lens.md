# Miniature camera lens, 2 elements, 1.34 mm

- lens: US8526125B2/embodiment-2
- source: US8526125B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.34
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Hon Hai Precision Industry Co., Ltd. from the patent "Lens system". It
has 2 elements and 4 aspheric surfaces. The focal length is 1.34 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.026 | air | stop |
| 2 | 0.604 | 0.487 | 1.53 / 56 | element 1, asphere |
| 3 | 0.894 | 0.195 | air | asphere |
| 4 | 0.779 | 0.375 | 1.53 / 56 | element 2, asphere |
| 5 | 1.605 | 0.419 | air | asphere |
| 6 | infinity | 0.21 | 1.517 / 64 |  |
| 7 | infinity | 0.01 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.22 | -1.18E+00 | 6.42E+01 | -1.8E+03 | 2.64E+04 | -1.8E+05 | 4.36E+05 | 0 |
| 3 | -28.1 | 1.26E+00 | 1.1E+01 | -6.71E+01 | 9.71E+01 | 1.28E+03 | -3.91E+03 | 0 |
| 4 | -22.7 | 3.67E-01 | -8.6E+00 | 6.87E+00 | 4.73E+01 | 1.81E+02 | -1.11E+03 | -6.23E+02 |
| 5 | -4.08 | -7.04E-01 | -1.03E+00 | 5.56E+00 | -1.84E+01 | 5.76E+00 | 8.58E+01 | -1.31E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.34 | mm | 0.0075 | printed | text behind table 4 in text.md |
| f_1 | focal length of element 1 |  | 2.2 | mm | 0.0274 | printed | text behind table 4 in text.md |
| f_2 | focal length of element 2 |  | 2.46 | mm | 0.0102 | printed | text behind table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Embodiment 1 (tables 1 and 2) is left out: its two elements have the printed focal lengths, but
  together they give 1.30 mm instead of 1.35 mm and no sharp picture. A misprint is likely.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
