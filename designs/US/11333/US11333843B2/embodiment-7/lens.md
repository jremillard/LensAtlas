# Miniature camera lens, 4 elements, 1.09 mm, f/2.08

- lens: US11333843B2/embodiment-7
- source: US11333843B2
- example: Embodiment 7, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.07
- f_number: 2.08
- half_field_deg: 43.16
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Four-piece dual waveband
optical lens system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.07 mm at
f/2.08, with a half field of 43.16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.155 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.003 | air | stop |
| 2 | 1.308 | 0.358 | 1.54 / 56 | element 1, asphere |
| 3 | -0.66 | 0.126 | air | asphere |
| 4 | -0.299 | 0.173 | 1.66 / 20.37 | element 2, asphere |
| 5 | -0.571 | 0.027 | air | asphere |
| 6 | -3.003 | 0.264 | 1.54 / 56 | element 3, asphere |
| 7 | -0.52 | 0.027 | air | asphere |
| 8 | 0.592 | 0.178 | 1.66 / 20.37 | element 4, asphere |
| 9 | 0.366 | 0.355 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 |  |
| 11 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -41.607 | -5.9333E-01 | 8.8565E+01 | -3.7276E+03 | 6.8396E+04 | -6.5409E+05 | 2.5169E+06 |
| 3 | 1.0694 | -8.409E-01 | -5.7592E+01 | 1.3826E+03 | -1.7025E+04 | 9.9661E+04 | -2.1192E+05 |
| 4 | -0.60472 | -2.8862E+00 | 4.7909E+01 | 5.8531E+02 | -1.402E+04 | 1.0317E+05 | -2.475E+05 |
| 5 | 0.0067461 | -1.9794E+00 | 2.677E+01 | -4.6763E+01 | -5.5032E+02 | 3.0796E+03 | -4.1072E+03 |
| 6 | -337.66 | 1.9909E+00 | -1.5468E+01 | 4.1606E+01 | 4.4807E+01 | -6.3333E+02 | 1.1767E+03 |
| 7 | -7.5351 | 2.0931E+00 | -1.2634E+01 | 9.2746E+00 | 1.9541E+02 | -6.9395E+02 | 7.3969E+02 |
| 8 | -4.7683 | -6.6579E-01 | -4.499E+00 | -1.8673E+00 | 7.8209E+01 | -2.0536E+02 | 1.6258E+02 |
| 9 | -5.1773 | -2.241E-01 | -4.8883E+00 | 1.8897E+01 | -3.43E+01 | 3.0355E+01 | -1.0842E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.07 | mm | 0.0235 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal length is 1.089 mm, 1.8 % above the printed 1.07 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
