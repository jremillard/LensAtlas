# Camera lens, 7 elements, 8 mm

- lens: US12097805B2/example-1
- source: US12097805B2
- example: Example 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus,
in-vehicle system, and moving apparatus". It has 7 elements and 6 aspheric surfaces. The focal
length is 8 mm.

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
| 1 | 6.44 | 3.74 | 1.661 / 57 | element 1, asphere |
| 2 | 7.77 | 1.27 | air | asphere |
| 3 | 11.42 | 2.94 | 1.861 / 26.8 | element 2, asphere |
| 4 | 5.11 | 1.29 | air | asphere |
| 5 | 10.17 | 2.89 | 1.841 / 44.3 | element 3 |
| 6 | 3.93 | 2.89 | air |  |
| 7 | 6.69 | 1.05 | 1.535 / 49.7 | element 4 |
| 8 | -6.62 | 0.62 | air |  |
| 9 | infinity | 1.23 | air | stop |
| 10 | 5.8 | 1.14 | 1.631 / 58.5 | element 5 |
| 11 | -5.73 | 0.1 | air |  |
| 12 | -4.74 | 0.25 | 1.859 / 28.8 | element 6 |
| 13 | 9.79 | 0.11 | air |  |
| 14 | 7.71 | 1.58 | 1.657 / 57.2 | element 7, asphere |
| 15 | -6.3 | 1.21 | air | asphere |
| 16 | infinity | 0.65 | 1.56 / 56 |  |
| 17 | infinity | 1.64 | air |  |
| 18 | infinity | 0.3 | 1.5 / 63 |  |
| 19 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.7428199 | -5.19E-04 | 1.66E-06 | -2.49E-08 | 5.58E-11 | 1.22E-12 | -6.48E-15 |
| 2 | 0.01008412 | -2.11E-03 | 7.9E-05 | -1.9E-06 | 2.9E-08 | -2.17E-10 | 0 |
| 3 | 0 | 3.75E-04 | 3.57E-06 | -4.36E-08 | -1.43E-09 | -3.2E-11 | 0 |
| 4 | 0 | 9.22E-04 | -1.11E-04 | 9.53E-08 | 1.25E-07 | 2.22E-10 | 0 |
| 14 | -25.146264 | 1.14E-03 | -3.51E-05 | -1.16E-05 | 9.47E-07 | 0 | 0 |
| 15 | 0 | -5.44E-03 | 7.92E-04 | -6.03E-05 | 2.05E-06 | -2.46E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
