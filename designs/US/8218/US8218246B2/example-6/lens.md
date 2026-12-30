# Zoom lens, 17 elements, 4.23 mm, f/1.66

- lens: US8218246B2/example-6
- source: US8218246B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.23
- f_number: 1.66
- half_field_deg: 6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It has
17 elements and 5 aspheric surfaces. The focal length is 4.23 mm at f/1.66, with a half field of 6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 307.127 | 3.2 | 1.84666 / 23.9 | element 1 |
| 2 | 80.73 | 1.62 | air |  |
| 3 | 103.464 | 7.87 | 1.59319 / 67.9 | element 2 |
| 4 | -418.544 | 0.2 | air |  |
| 5 | 59.873 | 8.61 | 1.497 / 81.5 | element 3 |
| 6 | 461.724 | 0.2 | air |  |
| 7 | 53.96 | 4.55 | 1.83481 / 42.7 | element 4 |
| 8 | 108.675 | 0.89 | air |  |
| 9 | 67.704 | 1.15 | 2.00069 / 25.5 | element 5 |
| 10 | 10.773 | 3.9 | air |  |
| 11 | 118.914 | 1 | 1.864 / 40.6 | element 6 |
| 12 | 30.368 | 2.35 | air | asphere |
| 13 | -29.183 | 0.85 | 1.7725 / 49.6 | element 7 |
| 14 | 34.47 | 0.82 | air |  |
| 15 | 28.05 | 3.1 | 1.94595 / 18 | element 8 |
| 16 | -59.267 | 49.06 | air |  |
| 17 | infinity | 2.73 | air | stop |
| 18 | 90.514 | 0.8 | 1.883 / 40.8 | element 9 |
| 19 | 19.387 | 4.2 | 1.84666 / 23.9 | element 10 |
| 20 | -15.123 | 0.8 | 2.0033 / 28.3 | element 11 |
| 21 | 66.532 | 4.75 | air |  |
| 22 | 46.28 | 3.6 | 1.58313 / 59.4 | element 12, asphere |
| 23 | -26.723 | 0.2 | air | asphere |
| 24 | -196.513 | 2 | 1.48749 / 70.2 | element 13 |
| 25 | -34.768 | 0.8 | 1.80518 / 25.4 | element 14 |
| 26 | -243.969 | 12.95 | air |  |
| 27 | 30.593 | 3.6 | 1.58313 / 59.4 | element 15, asphere |
| 28 | -49.603 | 0.2 | air | asphere |
| 29 | 90.903 | 0.9 | 1.92286 / 18.9 | element 16 |
| 30 | 28.594 | 3.5 | 1.51633 / 64.1 | element 17 |
| 31 | -37.301 | 5.49 | air |  |
| 32 | infinity | 0.8 | 1.5242 / 60 |  |
| 33 | infinity | 2.43 | 1.544 / 70 |  |
| 34 | infinity | 1.5 | air |  |
| 35 | infinity | 20 | 1.58913 / 61.1 |  |
| 36 | infinity | 0.5 | 1.49831 / 65.1 |  |
| 37 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 12 | -11.7018 | 0 | 5.69177E-05 | 0 | -1.25418E-07 | 0 | 1.94051E-09 | 0 |
| 22 | 4.27644 | 2.58441E-05 | 0 | -2.30847E-06 | 0 | -2.2716E-09 | 0 | 1.69565E-10 |
| 23 | -5.05413 | 8.16476E-06 | 0 | -3.93873E-06 | 0 | 2.4764E-08 | 0 | -8.25429E-11 |
| 27 | -0.166915 | 0 | 2.04977E-05 | 0 | -2.14663E-07 | 0 | 1.90469E-09 | 0 |
| 28 | -7.57115 | 0 | 3.00478E-05 | 0 | -2.02311E-07 | 0 | 2.17514E-09 | 0 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 12 | -4.76668E-12 | 0 | 7.87486E-14 |
| 22 | 0 | -1.00008E-12 | 0 |
| 23 | 0 | 0 | 0 |
| 27 | 2.10665E-11 | 0 | 0 |
| 28 | 2.12527E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.23 | mm | 0.0169 | printed | lens table of Example 6 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 22.51 | mm | 0.09 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8, 16, 26, 31 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
