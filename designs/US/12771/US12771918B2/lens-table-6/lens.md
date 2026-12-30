# Camera lens, 9 elements, 9 mm

- lens: US12771918B2/lens-table-6
- source: US12771918B2
- example: Lens table 6, in text.md
- type: camera lens
- elements: 9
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

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus, and
in-vehicle system". It has 9 elements and 10 aspheric surfaces. The focal length is 9 mm.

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
| 1 | 9.336 | 3.531 | 1.69 / 30.9 | element 1, asphere |
| 2 | 6.897 | 0.945 | air | asphere |
| 3 | 19.842 | 2.214 | 1.633 / 23.2 | element 2, asphere |
| 4 | 7.804 | 2.12 | air | asphere |
| 5 | -9.323 | 4.463 | 1.789 / 47.2 | element 3 |
| 6 | -9.581 | 4.084 | air |  |
| 7 | infinity | 0.197 | air | stop |
| 8 | 8.688 | 1.417 | 1.531 / 55.9 | element 4, asphere |
| 9 | -74.462 | 2.083 | air | asphere |
| 10 | 14.942 | 2.202 | 1.528 / 76.1 | element 5 |
| 11 | -9.472 | 0.197 | air |  |
| 12 | -11.417 | 1.301 | 1.531 / 55.9 | element 6, asphere |
| 13 | 8.575 | 0.56 | air | asphere |
| 14 | 8.446 | 3.761 | 1.595 / 67.5 | element 7 |
| 15 | -6.751 | 1.001 | 1.762 / 26.4 | element 8 |
| 16 | 11.985 | 0.204 | air |  |
| 17 | 11.566 | 2.979 | 1.694 / 52.7 | element 9, asphere |
| 18 | -89.403 | 1.201 | air | asphere |
| 19 | infinity | 0.58 | 1.517 / 63.9 |  |
| 20 | infinity | 0.151 | air |  |
| 21 | infinity | 0.5 | 1.517 / 63.9 |  |
| 22 | infinity | 0.541 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -7.28 | 3.01E-04 | -4.2E-05 | 1E-06 | -1.1E-08 | 4.52E-11 |
| 2 | -0.253 | -1.75E-03 | -7E-06 | 1E-06 | -2.95E-08 | 2.5E-10 |
| 3 | 0 | 5.46E-04 | -2.4E-05 | 0 | 0 | 0 |
| 4 | 0 | 8.2E-04 | -4.7E-05 | 0 | 0 | 0 |
| 8 | 0 | -1.78E-04 | 3E-06 | 0 | 0 | 0 |
| 9 | 0 | -1.31E-04 | 7E-06 | 0 | 0 | 0 |
| 12 | 0 | -4.52E-04 | 1E-06 | 0 | 0 | 0 |
| 13 | 0 | 3E-04 | 2E-06 | 0 | 0 | 0 |
| 17 | 0 | -1.34E-04 | 3.7E-05 | -2E-06 | 7.59E-08 | -9.22E-10 |
| 18 | 0 | -3.85E-03 | 2.41E-04 | -9E-06 | 2.16E-07 | -2.14E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.051 | printed | lens table of Lens table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
