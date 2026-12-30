# Zoom lens, 9 elements, 5.6 to 26.45 mm, f/2.88 to 4.89

- lens: US7193790B2/example-3
- source: US7193790B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.6 to 26.45
- f_number: 2.88 to 4.89
- half_field_deg: 32.5 to 7.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 9 elements and 3 aspheric surfaces. The focal length is 5.6 to 26.45 mm
at f/2.88 to 4.89, with a half field of 32.5 to 7.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.6 | 2.88 | 32.5 | 0.4 | 13.7 | 5.04 | 1.16412 |
| 2 | 20.46 | not given | not given | 12.58 | 1.48 | 9.83 | 4.183222 |
| 3 | 26.45 | 4.89 | 7.7 | 14.18 | 0.6 | 13.92 | 3.658772 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.161 | 0.8 | 1.84666 / 23.9 | element 1 |
| 2 | 22.737 | 2.8 | 1.696797 / 55.5 | element 2 |
| 3 | -249.556 | d3 | air |  |
| 4 | 51.379 | 0.65 | 1.882997 / 40.8 | element 3 |
| 5 | 6.277 | 2.56 | air |  |
| 6 | -37.365 | 0.6 | 1.701536 / 41.2 | element 4 |
| 7 | 28.813 | 0.6 | air |  |
| 8 | 11.843 | 1.7 | 1.92286 / 18.9 | element 5 |
| 9 | 30.792 | d9 | air |  |
| 10 | infinity | -0.3 | air | stop |
| 11 | 7.584 | 2.3 | 1.583126 / 59.4 | element 6, asphere |
| 12 | -16.263 | 0.1 | air | asphere |
| 13 | 4.396 | 1.7 | 1.48749 / 70.2 | element 7 |
| 14 | 11.882 | 1.1 | 1.84666 / 23.9 | element 8 |
| 15 | 3.381 | d15 | air |  |
| 16 | 10.627 | 2 | 1.7433 / 49.3 | element 9, asphere |
| 17 | 277.104 | 1.38 | air |  |
| 18 | infinity | 0.36 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.36 | air |  |
| 20 | infinity | 0.58 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0.40372 | -2.68674E-04 | -4.63426E-06 | 1.69402E-07 | 1.36982E-07 |
| 12 | 0 | 4.31807E-04 | -4.69007E-06 | 2.12783E-06 | 0 |
| 16 | 0 | 3.12388E-06 | 9.58565E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.6 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 20.46 | mm | 0.0818 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 26.45 | mm | 0.106 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
