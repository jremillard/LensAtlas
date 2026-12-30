# Zoom lens, 7 elements, 1 to 5.56 mm, f/1.8 to 2.4

- lens: US5134524A/example-19
- source: US5134524A
- example: Example 19, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.56
- f_number: 1.8 to 2.4
- half_field_deg: 24.55 to 4.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focus type zoom lens". It has 7 elements
and 5 aspheric surfaces. The focal length is 1 to 5.56 mm at f/1.8 to 2.4, with a half field of
24.55 to 4.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d11 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.8 | 24.55 | 0.22 | 1.8 | 1.3 | 0.94396 |
| 2 | 2.55 | not given | not given | 1.96 | 0.74 | 0.99 | 1.24787 |
| 3 | 5.56 | 2.4 | 4.7 | 2.98 | 0.12 | 1.34 | 0.90718 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.052 | 0.139 | 1.80518 / 25.4 | element 1 |
| 2 | 3.036 | 0.107 | air |  |
| 3 | 2.324 | 0.731 | 1.60311 / 60.7 | element 2, asphere |
| 4 | -7.803 | d4 | air | asphere |
| 5 | -2.491 | 0.086 | 1.7725 / 49.6 | element 3 |
| 6 | 0.743 | 0.307 | air | asphere |
| 7 | 1.815 | 0.247 | 1.84666 / 23.9 | element 4 |
| 8 | 6.787 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 2.027 | 0.301 | 1.51633 / 64.1 | element 5, asphere |
| 11 | -5.187 | d11 | air |  |
| 12 | 2.31 | 0.086 | 1.84666 / 23.9 | element 6 |
| 13 | 1.1 | 0.016 | air |  |
| 14 | 1.154 | 0.462 | 1.60311 / 60.7 | element 7 |
| 15 | -2.393 | 0.537 | air | asphere |
| 16 | infinity | 0.645 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -4.342E-03 | -8.034E-04 | -2.515E-04 |
| 4 | 0 | 4.136E-03 | -5.524E-04 | -5.521E-06 |
| 6 | 0 | -4.234E-01 | 2.568E-01 | -2.252E+00 |
| 10 | 0 | -4.451E-02 | 1.977E-03 | -9.095E-03 |
| 15 | 0 | 2.149E-02 | -1.911E-02 | -2.58E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 19 in text.md |
| f_2 | focal length | position 2 | 2.55 | mm | 0.0102 | printed | lens table of Example 19 in text.md |
| f_3 | focal length | position 3 | 5.56 | mm | 0.0222 | printed | lens table of Example 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
