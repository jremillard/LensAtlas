# Camera lens, 9 elements, 9 mm

- lens: US12771918B2/lens-table-8
- source: US12771918B2
- example: Lens table 8, in text.md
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
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.351 | 4.211 | 1.731 / 40.3 | element 1, asphere |
| 2 | 4.864 | 1.743 | air | asphere |
| 3 | -1407.538 | 1.165 | 1.531 / 55.9 | element 2, asphere |
| 4 | 12.291 | 1.534 | air | asphere |
| 5 | -9.703 | 4.244 | 1.817 / 46.4 | element 3 |
| 6 | -11.233 | 0.394 | air |  |
| 7 | 9.668 | 1.956 | 1.531 / 55.9 | element 4, asphere |
| 8 | 111.734 | 4.576 | air | asphere |
| 9 | infinity | 0.203 | air | stop |
| 10 | 14.149 | 3.253 | 1.595 / 67.5 | element 5 |
| 11 | -12.521 | 0.195 | air |  |
| 12 | -15.691 | 1.545 | 1.531 / 55.9 | element 6, asphere |
| 13 | 33.445 | 0.207 | air | asphere |
| 14 | 13.191 | 3.881 | 1.603 / 65.2 | element 7 |
| 15 | -7.603 | 2.781 | 1.762 / 26.4 | element 8 |
| 16 | 30.215 | 1.243 | air |  |
| 17 | 13.789 | 4.502 | 1.59 / 60.9 | element 9, asphere |
| 18 | -116.414 | 1.205 | air | asphere |
| 19 | infinity | 0.58 | 1.517 / 63.9 |  |
| 20 | infinity | 0.151 | air |  |
| 21 | infinity | 0.5 | 1.517 / 63.9 |  |
| 22 | infinity | 0.541 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -6.31 | 2.29E-04 | -3.5E-05 | 1E-06 | -7.39E-09 | 2.72E-11 |
| 2 | -0.352 | -1.92E-03 | -4.7E-05 | 5E-06 | -2.25E-07 | 4.15E-09 |
| 3 | 0 | 7.79E-04 | -3.4E-05 | 0 | 0 | 0 |
| 4 | 0 | 4.23E-04 | -5.1E-05 | 0 | 0 | 0 |
| 7 | 0 | -1.5E-04 | 1E-06 | 0 | 0 | 0 |
| 8 | 0 | -4.9E-05 | 3E-06 | 0 | 0 | 0 |
| 12 | 0 | -1.56E-04 | 1E-06 | 0 | 0 | 0 |
| 13 | 0 | 1.86E-04 | 4E-06 | 0 | 0 | 0 |
| 17 | 0 | 6E-06 | 1.2E-05 | -1E-06 | 1.49E-08 | -1.14E-10 |
| 18 | 0 | -3.59E-03 | 1.93E-04 | -6E-06 | 1.06E-07 | -7.54E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.051 | printed | lens table of Lens table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
