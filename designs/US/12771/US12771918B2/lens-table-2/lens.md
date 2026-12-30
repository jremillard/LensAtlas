# Miniature camera lens, 6 elements, 9 mm

- lens: US12771918B2/lens-table-2
- source: US12771918B2
- example: Lens table 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup
apparatus, and in-vehicle system". It has 6 elements and 10 aspheric surfaces. The focal length is 9
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.017 | 4.238 | 1.809 / 40.4 | element 1, asphere |
| 2 | 4.39 | 2.505 | air | asphere |
| 3 | 225.586 | 2.391 | 1.531 / 55.9 | element 2, asphere |
| 4 | 13.458 | 2.896 | air | asphere |
| 5 | 26.978 | 4.494 | 1.805 / 46.4 | element 3 |
| 6 | -15.484 | 3.879 | air |  |
| 7 | infinity | 3.555 | air | stop |
| 8 | 10.445 | 2.93 | 1.531 / 55.9 | element 4, asphere |
| 9 | -7.913 | 0.189 | air | asphere |
| 10 | -13.075 | 3.51 | 1.633 / 23.2 | element 5, asphere |
| 11 | 9.321 | 1.31 | air | asphere |
| 12 | 10.051 | 4.491 | 1.59 / 60.9 | element 6, asphere |
| 13 | -19.619 | 3.443 | air | asphere |
| 14 | infinity | 0.58 | 1.517 / 63.9 |  |
| 15 | infinity | 0.151 | air |  |
| 16 | infinity | 0.5 | 1.517 / 63.9 |  |
| 17 | infinity | 0.541 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -7.98 | 4.56E-04 | -5E-05 | 1E-06 | -1.28E-08 | 5.45E-11 |
| 2 | -0.537 | -2.77E-03 | -2.1E-05 | 3E-06 | -7.07E-08 | 4.93E-10 |
| 3 | 0 | -6.21E-04 | 6E-06 | 0 | 0 | 0 |
| 4 | 0 | -3.33E-04 | 4E-06 | 0 | 0 | 0 |
| 8 | 0 | 6.2E-05 | 1E-06 | 0 | 0 | 0 |
| 9 | 0 | 6.7E-04 | -1E-06 | 0 | 0 | 0 |
| 10 | 0 | -6.63E-04 | 1E-05 | 0 | 0 | 0 |
| 11 | 0 | -8.58E-04 | 9E-06 | 0 | 0 | 0 |
| 12 | 0 | -2.48E-04 | 4E-06 | -1.88E-07 | 4.23E-09 | 0 |
| 13 | -2.95 | -1.45E-03 | 6.7E-05 | -2E-06 | 2.25E-08 | -6.22E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.051 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
