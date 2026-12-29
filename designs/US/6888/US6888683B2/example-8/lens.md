# Zoom lens, 7 elements, 6.95 to 19.82 mm, f/2.8 to 4.73

- lens: US6888683B2/example-8
- source: US6888683B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.95 to 19.82
- f_number: 2.8 to 4.73
- half_field_deg: 33.2 to 12.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera". It has 7 elements and
3 aspheric surfaces. The focal length is 6.95 to 19.82 mm at f/2.8 to 4.73, with a half field of
33.2 to 12.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.95 | 2.8 | 33.2 | 17.74 | 5.32 | 1.71 | 2.5 | 1.108661 |
| 2 | 11.78 | not given | not given | 7.55 | 4.84 | 7.79 | 1.89 | 1.109114 |
| 3 | 19.82 | 4.73 | 12.95 | 1.74 | 4.17 | 16.83 | 0.98 | 1.116943 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.24 | 1.94 | 1.7433 / 49.3 | element 1 |
| 2 | 7.383 | 2.36 | air | asphere |
| 3 | 11.094 | 1.51 | 1.92286 / 18.9 | element 2 |
| 4 | 16.307 | d4 | air |  |
| 5 | infinity | 0.34 | air | stop |
| 6 | 8.692 | 1.57 | 1.7433 / 49.2 | element 3, asphere |
| 7 | 444.882 | 0.23 | air |  |
| 8 | 9.774 | 1.39 | 1.834807 / 42.7 | element 4 |
| 9 | -355.94 | 0.47 | air |  |
| 10 | -67.413 | 0.91 | 1.84666 / 23.8 | element 5 |
| 11 | 5.601 | d11 | air |  |
| 12 | 23.667 | 2.18 | 1.804 / 46.6 | element 6 |
| 13 | -88.791 | d13 | air |  |
| 14 | 14.655 | 1.66 | 1.583126 / 59.4 | element 7, asphere |
| 15 | 79.8 | d15 | air |  |
| 16 | infinity | 3.42 | 1.51633 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.87155E-04 | -1.36192E-06 | -1.06179E-08 | -1.63504E-09 |
| 6 | 0 | -1.30067E-04 | -4.70732E-06 | 6.20192E-07 | -3.33052E-08 |
| 14 | 0 | -2.41553E-04 | 5.8419E-06 | -2.57982E-07 | 3.30841E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.95 | mm | 0.0278 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 11.78 | mm | 0.0471 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 19.82 | mm | 0.0793 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
