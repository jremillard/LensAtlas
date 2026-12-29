# Zoom lens, 8 elements, 100 to 188.9 mm, f/4.1 to 5.8

- lens: US5270866A/example-2
- source: US5270866A
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 188.9
- f_number: 4.1 to 5.8
- half_field_deg: 31 to 17.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 8 elements and one
aspheric surface. The focal length is 100 to 188.9 mm at f/4.1 to 5.8, with a half field of 31 to
17.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4.1 | 31 | 50.27 | 31.97 | 49.17471 |
| 2 | 138.9 | not given | not given | 26.33 | 16.52 | 88.587972 |
| 3 | 188.9 | 5.8 | 17.65 | 2.21 | 23.63 | 105.617938 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1295.06 | 4.72 | 1.744 / 44.7 | element 1 |
| 2 | 50.4 | 7.86 | air | asphere |
| 3 | 58.45 | 10.63 | 1.72825 / 28.5 | element 2 |
| 4 | 149.56 | d4 | air |  |
| 5 | 54.94 | 9.77 | 1.51633 / 64.1 | element 3 |
| 6 | -185.41 | 0.42 | air |  |
| 7 | 43.43 | 13.55 | 1.51633 / 64.1 | element 4 |
| 8 | 217.43 | 1.93 | air |  |
| 9 | -159.29 | 8.94 | 1.80518 / 25.4 | element 5 |
| 10 | 38.19 | 2.97 | air |  |
| 11 | 115.08 | 5.11 | 1.72825 / 28.5 | element 6 |
| 12 | -101.53 | d12 | air |  |
| 13 | 3490.42 | 8.18 | 1.6398 / 34.5 | element 7 |
| 14 | -90.63 | 4.76 | air |  |
| 15 | -65.39 | 4.17 | 1.60311 / 60.7 | element 8 |
| 16 | 257.28 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 7.105E-08 | 1.598E-11 | -5.112E-16 | -2.34E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 138.9 | mm | 0.556 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 188.9 | mm | 0.756 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
