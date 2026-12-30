# Camera lens, 7 elements, 8.6 mm

- lens: US12097805B2/example-2
- source: US12097805B2
- example: Example 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.6
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus,
in-vehicle system, and moving apparatus". It has 7 elements and 3 aspheric surfaces. The focal
length is 8.6 mm.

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
| 1 | 6.39 | 2.85 | 1.697 / 55.5 | element 1, asphere |
| 2 | 9.32 | 0.5 | air | asphere |
| 3 | 9.52 | 2 | 1.86 / 36 | element 2 |
| 4 | 3.97 | 3.57 | air |  |
| 5 | -16.14 | 1.53 | 1.85 / 32 | element 3 |
| 6 | -10.06 | 1.13 | air |  |
| 7 | -9.59 | 2 | 1.576 / 61.8 | element 4 |
| 8 | -6.11 | 1.5 | air |  |
| 9 | infinity | 0.5 | air | stop |
| 10 | 4.53 | 1.69 | 1.487 / 70.2 | element 5 |
| 11 | -4.43 | 0.5 | air |  |
| 12 | -3.76 | 1 | 1.85 / 32 | element 6 |
| 13 | 261.47 | 0.5 | air |  |
| 14 | 9.24 | 2.42 | 1.686 / 55.9 | element 7 |
| 15 | -15.32 | 0.96 | air | asphere |
| 16 | infinity | 1.3 | 1.516 / 64.1 |  |
| 17 | infinity | 1.04 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 1 | -0.8846558 | -2.39E-04 | 2.32E-06 | -6.78E-08 | -1.49E-10 | 2.35E-12 | 2.7E-14 |
| 2 | 0 | -8.85E-04 | 1.41E-06 | 9.46E-07 | -2.83E-08 | 2.68E-10 | 0 |
| 15 | 0 | -3E-03 | 3.64E-04 | -2.41E-05 | 1.14E-06 | -1.88E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.6 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
