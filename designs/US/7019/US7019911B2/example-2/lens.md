# Zoom lens, 7 elements, 6.09 to 24.17 mm, f/2.8 to 5.7

- lens: US7019911B2/example-2
- source: US7019911B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.09 to 24.17
- f_number: 2.8 to 5.7
- half_field_deg: 30.25 to 8.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the same". It has 7 elements and 2 aspheric surfaces. The focal length is 6.09 to 24.17 mm at
f/2.8 to 5.7, with a half field of 30.25 to 8.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 6.09 | 2.8 | 30.25 | 19 | 5.65 | 3.96 | 1.320839 |
| 2 | 12.21 | not given | not given | 6.54 | 13.19 | 3.62 | 1.322605 |
| 3 | 24.17 | 5.7 | 8.35 | 0.78 | 28.27 | 1.34 | 1.326192 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 186.908 | 1.7 | 1.6935 / 53.3 | element 1 |
| 2 | 5.4 | 1.98 | air | asphere |
| 3 | 9.188 | 2 | 1.76182 / 26.5 | element 2 |
| 4 | 20.411 | d4 | air |  |
| 5 | infinity | 2 | air | stop |
| 6 | 5.183 | 2.2 | 1.8061 / 40.7 | element 3, asphere |
| 7 | 23.821 | 0.5 | 1.69895 / 30.1 | element 4 |
| 8 | 4.549 | 0.6 | air |  |
| 9 | 9.64 | 0.5 | 1.8061 / 33.3 | element 5 |
| 10 | 4.317 | 2.6 | 1.58313 / 59.4 | element 6 |
| 11 | -23.713 | d11 | air |  |
| 12 | 17.314 | 1.6 | 1.48749 / 70.2 | element 7 |
| 13 | infinity | d13 | air |  |
| 14 | infinity | 2 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.47397 | 1.39245E-03 | -1.76536E-05 | 1.93211E-07 | 2.302745E-09 |
| 6 | -0.760196 | 3.94992E-04 | 8.06311E-06 | 1.52192E-07 | 2.302745E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.09 | mm | 0.0244 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 12.21 | mm | 0.0488 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 24.17 | mm | 0.0967 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
