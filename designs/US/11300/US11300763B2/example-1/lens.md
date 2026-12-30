# Telephoto lens, 18 elements, 390.15 mm, f/2.91

- lens: US11300763B2/example-1
- source: US11300763B2
- example: Example 1, in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 390.15
- f_number: 2.91
- half_field_deg: 3.17
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus".
It has 18 elements and one aspheric surface. The focal length is 390.15 mm at f/2.91, with a half
field of 3.17 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.17 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 280.819 | 13.31 | 1.59349 / 67 | element 1, asphere |
| 2 | -662.008 | 155.41 | air |  |
| 3 | 83.002 | 10 | 1.43387 / 95.1 | element 2 |
| 4 | 2343.445 | 0.2 | air |  |
| 5 | 246.274 | 1.7 | 1.85478 / 24.8 | element 3 |
| 6 | 51.565 | 1.83 | air |  |
| 7 | 52.263 | 11.35 | 1.43387 / 95.1 | element 4 |
| 8 | 705.477 | 9.27 | air |  |
| 9 | 52.406 | 5.29 | 1.89286 / 20.4 | element 5 |
| 10 | 105.791 | 0.3 | air |  |
| 11 | 76.403 | 1.5 | 1.65412 / 39.7 | element 6 |
| 12 | 31.854 | 13.02 | 1.43875 / 94.7 | element 7 |
| 13 | -2658.46 | 2 | air |  |
| 14 | 668.114 | 1.2 | 1.83481 / 42.7 | element 8 |
| 15 | 41.557 | 18.61 | air |  |
| 16 | infinity | 2.1 | air | stop |
| 17 | -336.337 | 2.76 | 1.43875 / 94.7 | element 9 |
| 18 | -67.619 | 1 | air |  |
| 19 | 228.172 | 3.68 | 1.80518 / 25.5 | element 10 |
| 20 | -75.22 | 1.3 | 1.6968 / 55.5 | element 11 |
| 21 | 53.781 | 3.35 | air |  |
| 22 | -81.585 | 1.2 | 1.618 / 63.4 | element 12 |
| 23 | 118.4 | 3.46 | air |  |
| 24 | 87.428 | 2.72 | 1.84666 / 23.8 | element 13 |
| 25 | -507.253 | 3.5 | air |  |
| 26 | infinity | 2 | 1.51633 / 64.1 |  |
| 27 | infinity | 15.47 | air |  |
| 28 | -362.217 | 6.49 | 1.66565 / 35.6 | element 14 |
| 29 | -36.199 | 1.7 | 1.43875 / 94.7 | element 15 |
| 30 | 63.962 | 6.24 | air |  |
| 31 | 92.212 | 10.06 | 1.66565 / 35.6 | element 16 |
| 32 | -39.445 | 1.2 | 1.94595 / 18 | element 17 |
| 33 | -263.53 | 0.2 | air |  |
| 34 | 53.267 | 2.86 | 1.72047 / 34.7 | element 18 |
| 35 | 79.604 | 54.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.72042E-08 | -1.87003E-13 | 2.28183E-18 | -8.44369E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 390.15 | mm | 1.56 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 54.9 | mm | 0.22 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
