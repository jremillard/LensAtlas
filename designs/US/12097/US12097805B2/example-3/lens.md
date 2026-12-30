# Camera lens, 7 elements, 14.5 mm

- lens: US12097805B2/example-3
- source: US12097805B2
- example: Example 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus,
in-vehicle system, and moving apparatus". It has 7 elements and 4 aspheric surfaces. The focal
length is 14.5 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.3 | 4.54 | 1.861 / 37.1 | element 1, asphere |
| 2 | 29.93 | 2.11 | air | asphere |
| 3 | -78.81 | 1.05 | 1.963 / 24.1 | element 2 |
| 4 | 41.3 | 2.25 | air |  |
| 5 | -54.67 | 0.88 | 1.963 / 24.1 | element 3 |
| 6 | 56.88 | 3.51 | air |  |
| 7 | -99.86 | 3.23 | 1.923 / 27.3 | element 4 |
| 8 | -17.38 | 10.33 | air |  |
| 9 | infinity | 0.84 | air | stop |
| 10 | 8.26 | 2.011795757 | 1.628 / 53.5 | element 5 |
| 11 | -6.64 | 0.64 | air |  |
| 12 | -5.36 | 0.31 | 1.946 / 24.2 | element 6 |
| 13 | -48.45 | 1.56 | air |  |
| 14 | 9.8 | 4.48 | 1.583 / 59.4 | element 7, asphere |
| 15 | -1000 | 0.96 | air | asphere |
| 16 | infinity | 1.3 | 1.516 / 64.1 |  |
| 17 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.4951006 | -2.28E-04 | 2.47E-06 | -2.16E-08 | 6.87E-11 | -5.44E-14 |
| 2 | 3.304494 | -4.53E-04 | 1.05E-05 | -1.46E-07 | 1.04E-09 | -2.86E-12 |
| 14 | 0 | -2.05E-03 | 2.68E-04 | -2.65E-05 | 1.2E-06 | -2.04E-08 |
| 15 | 0 | -1.18E-02 | 9.86E-04 | -4.88E-05 | 1.25E-06 | -1.23E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.5 | mm | 0.058 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
