# Zoom lens, 13 elements, 3.92 mm, f/1.65

- lens: US10678031B2/lens-table-5
- source: US10678031B2
- example: Lens table 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.92
- f_number: 1.65
- half_field_deg: 39.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus including
the zoom lens, and image pickup system including the zoom lens". It has 13 elements and 5 aspheric
surfaces. The focal length is 3.92 mm at f/1.65, with a half field of 39.24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.24 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.43 | 1.35 | 1.85478 / 24.8 | element 1 |
| 2 | 30.048 | 7.15 | 1.62299 / 58.2 | element 2, asphere |
| 3 | 312.657 | 0.15 | air |  |
| 4 | 33.303 | 3.28 | 1.6968 / 55.5 | element 3 |
| 5 | 95.941 | 0.59 | air |  |
| 6 | 90.907 | 0.8 | 1.83481 / 42.7 | element 4 |
| 7 | 7.616 | 3.55 | air |  |
| 8 | 43.227 | 0.6 | 1.76385 / 48.5 | element 5 |
| 9 | 13.074 | 2.7 | air |  |
| 10 | -23.176 | 0.6 | 1.6968 / 55.5 | element 6 |
| 11 | 39.227 | 0.1 | air |  |
| 12 | 18.96 | 1.92 | 1.92286 / 18.9 | element 7 |
| 13 | -371.553 | 33.08 | air |  |
| 14 | infinity | 6.07 | air | stop |
| 15 | 10.558 | 5.05 | 1.497 / 81.5 | element 8, asphere |
| 16 | -57.427 | 6.1 | air | asphere |
| 17 | 60.983 | 0.6 | 1.95375 / 32.3 | element 9 |
| 18 | 9.452 | 2.47 | 1.497 / 81.5 | element 10 |
| 19 | 116.223 | 0.38 | air |  |
| 20 | 8.06 | 2.83 | 1.497 / 81.5 | element 11, asphere |
| 21 | -31.288 | 3.86 | air | asphere |
| 22 | -60.844 | 0.4 | 1.8515 / 40.8 | element 12 |
| 23 | 8.477 | 2.59 | air |  |
| 24 | 18.199 | 1.97 | 1.91082 / 35.3 | element 13 |
| 25 | -22.005 | 2.49 | air |  |
| 26 | infinity | 1.75 | 1.51633 / 64.1 |  |
| 27 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.10388E-04 | 6.25615E-08 | -6.95772E-11 | 1.48193E-14 | 0 |
| 15 | -1.668 | 0 | 1.08233E-04 | -2.32732E-07 | 3.8933E-09 | -2.28046E-11 |
| 16 | 0 | 0 | 2.37556E-05 | 1.67969E-08 | 0 | 0 |
| 20 | 0 | 0 | -1.85236E-04 | -1.31069E-06 | -8.8907E-08 | 1.06936E-09 |
| 21 | 0 | 0 | 1.78207E-04 | -1.32686E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.92 | mm | 0.0157 | printed | lens table of Lens table 5 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.15 | mm | 0.0166 | printed | lens table of Lens table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 13, 14, 21, 23 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
