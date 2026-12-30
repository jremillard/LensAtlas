# Miniature camera lens, 7 elements, 5.2 mm, f/2.75

- lens: US7295387B1/example-6
- source: US7295387B1
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.2
- f_number: 2.75
- half_field_deg: 30.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Minolta Co., Ltd. from the patent "Lens optical system". It has 7
elements and 11 aspheric surfaces. The focal length is 5.2 mm at f/2.75, with a half field of 30.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.99 | 0.28 | 1.755 / 27.6 | element 1, asphere |
| 2 | 6.17 | 2.41 | 1.667 / 52.6 | element 2, asphere |
| 3 | 59.98 | 0.3 | air | asphere |
| 4 | 23.81 | 0.28 | 1.72 / 50.3 | element 3, asphere |
| 5 | 3.63 | 2.15 | air | asphere |
| 6 | 19.99 | 1.56 | 1.805 / 25.4 | element 4, asphere |
| 7 | -4.72 | 0.28 | 1.75 / 35.2 | element 5 |
| 8 | 12.5 | 12.8 | air | asphere |
| 9 | infinity | 0.1 | air | stop |
| 10 | 5.63 | 2.97 | 1.713 / 53.9 | element 6, asphere |
| 11 | -8.33 | 0.1 | air | asphere |
| 12 | -6.42 | 1.34 | 1.805 / 25.4 | element 7, asphere |
| 13 | -27.54 | 6.53 | air | asphere |
| 14 | infinity | 3.4 | 1.517 / 64.1 |  |
| 15 | infinity | 1.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 |
|---|---|---|---|---|---|
| 1 | 0 | -1.14E-04 | 3.31E-06 | -1.21E-07 | 2.55E-09 |
| 2 | 0 | -8.21E-04 | 3.13E-05 | -1.58E-06 | 2.13E-08 |
| 3 | 0 | -5.33E-06 | -1.34E-07 | 6.52E-08 | -2.45E-10 |
| 4 | 0 | -1.9E-04 | 2.79E-06 | 1.01E-06 | -2.38E-08 |
| 5 | 0 | -1.93E-03 | -2.31E-05 | -3.04E-06 | -1.01E-07 |
| 6 | 0 | -3.98E-03 | 7.53E-05 | -2.21E-06 | -2.84E-08 |
| 8 | 0 | -4.4E-03 | 1.48E-04 | -5.67E-06 | 0 |
| 10 | 0 | -7.81E-04 | -5.46E-05 | -7.39E-06 | -4.74E-07 |
| 11 | 0 | -1.28E-03 | 3.05E-05 | -1.4E-05 | 7.32E-07 |
| 12 | 0 | 8.1E-03 | -2.3E-04 | 4E-06 | 0 |
| 13 | 0 | 6.58E-03 | 6.09E-05 | 1.33E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.2 | mm | 0.051 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 3, 8, 13 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
