# Camera lens, 10 elements, 9 mm

- lens: US12771918B2/lens-table-3
- source: US12771918B2
- example: Example 2 at 25 °C, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- f_number: not given
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus,
and in-vehicle system". It has 10 elements and 10 aspheric surfaces. The focal length is 9 mm, with
a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 60 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9 | 3.957 | 1.537 / 56 | element 1, asphere |
| 2 | 3.971 | 2.339 | air | asphere |
| 3 | 76.561 | 2.066 | 1.905 / 35 | element 2 |
| 4 | 11.816 | 1.321 | air |  |
| 5 | 65.274 | 2.373 | 1.717 / 47.9 | element 3 |
| 6 | -11.386 | 0.272 | air |  |
| 7 | -12.365 | 2.336 | 1.537 / 56 | element 4, asphere |
| 8 | -18.596 | 0.424 | air | asphere |
| 9 | infinity | 0.164 | air | stop |
| 10 | 13.87 | 2.484 | 1.537 / 56 | element 5, asphere |
| 11 | -172.983 | 2.334 | air | asphere |
| 12 | 18.044 | 1.1 | 1.537 / 56 | element 6, asphere |
| 13 | 13.032 | 0.415 | air | asphere |
| 14 | 13.964 | 2.375 | 1.538 / 74.7 | element 7 |
| 15 | -11.083 | 0.603 | air |  |
| 16 | 62.775 | 4.533 | 1.595 / 67.7 | element 8 |
| 17 | -7.66 | 2.312 | 1.762 / 26.5 | element 9 |
| 18 | 26.055 | 0.2 | air |  |
| 19 | 17.957 | 3.962 | 1.537 / 56 | element 10, asphere |
| 20 | 51.93 | 1.783 | air | asphere |
| 21 | infinity | 0.58 | 1.517 / 64.2 |  |
| 22 | infinity | 0.15 | air |  |
| 23 | infinity | 0.5 | 1.517 / 64.2 |  |
| 24 | infinity | 0.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -9.29 | 3.62E-04 | -7.7E-05 | 3E-06 | -4.72E-08 | 4.23E-10 | -1.56E-12 |
| 2 | -0.511 | -2.61E-03 | -3.6E-05 | 4E-06 | 7.89E-08 | -1.05E-08 | 2.52E-10 |
| 7 | 0 | 3.38E-04 | 1.1E-05 | 0 | 0 | 0 | 0 |
| 8 | 0 | 2.84E-04 | -2.1E-05 | 0 | 0 | 0 | 0 |
| 10 | -0.851 | 2.78E-04 | -1.8E-05 | 8.66E-08 | -1.87E-08 | 0 | 0 |
| 11 | 0 | -9.4E-05 | 1.9E-05 | -1E-06 | 0 | 0 | 0 |
| 12 | 0 | 1.1E-05 | -3E-06 | 0 | 0 | 0 | 0 |
| 13 | 0 | 5.54E-04 | -9E-06 | 0 | 0 | 0 | 0 |
| 19 | -10 | -2E-05 | 5.6E-05 | -4E-06 | 1.55E-07 | -3.23E-09 | 2.75E-11 |
| 20 | 10 | -4.46E-03 | 2.52E-04 | -1.1E-05 | 3.22E-07 | -5.66E-09 | 4.35E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.051 | printed | text of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints each lens at 25 °C and at 85 °C. This is the lens at 25 °C.
