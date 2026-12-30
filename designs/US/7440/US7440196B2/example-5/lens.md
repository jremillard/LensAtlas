# Camera lens, 6 elements, 8.288 mm, f/2.84

- lens: US7440196B2/example-5
- source: US7440196B2
- example: Example 5, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.288
- f_number: 2.84
- half_field_deg: 29.77
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Imaging Corp. from the patent "Image forming optical system and image
pickup apparatus using the same". It has 6 elements and one aspheric surface. The focal length is
8.288 mm at f/2.84, with a half field of 29.77 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.765 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.943 | 0.55 | 1.51633 / 64.14 | element 1 |
| 2 | 6.459 | 1.63 | air |  |
| 3 | 11.609 | 1.43 | 2.0033 / 28.27 | element 2 |
| 4 | -35.108 | 0.6 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 4.858 | 1.95 | 1.816 / 46.62 | element 3 |
| 7 | -3.964 | 0.01 | 1.56384 / 60.67 | element 4 |
| 8 | -3.964 | 0.5 | 1.80518 / 25.42 | element 5 |
| 9 | 3.378 | 2.43 | air |  |
| 10 | -36.446 | 4.01 | 1.8061 / 40.92 | element 6, asphere |
| 11 | -5.253 | 3.03 | air |  |
| 12 | infinity | 1 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.49 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 1.928 | -2.93456E-03 | 7.98693E-05 | -1.41098E-05 | 1.02597E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.288 | mm | 0.0332 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
