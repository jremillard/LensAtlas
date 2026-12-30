# Zoom lens, 7 elements, 4.5 to 24.35 mm, f/2.74 to 7

- lens: US7289275B2/example-11
- source: US7289275B2
- example: Example 11, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 24.35
- f_number: 2.74 to 7
- half_field_deg: 33.85 to 7.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the system". It has 7 elements and 2 aspheric surfaces. The focal length is 4.5 to 24.35 mm
at f/2.74 to 7, with a half field of 33.85 to 7.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.5 | 2.74 | 33.85 | 23.38 | 3.95 | 4.25 | 0.502698 |
| 2 | 14.14 | not given | not given | 5.25 | 16.12 | 3.96 | 0.498051 |
| 3 | 24.35 | 7 | 7.05 | 1.8 | 28.69 | 3.25 | 0.505716 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.104 | 1.8 | 1.882997 / 40.8 | element 1 |
| 2 | 5.326 | 2.67 | air | asphere |
| 3 | 9.52 | 1.75 | 1.92286 / 18.9 | element 2 |
| 4 | 16.301 | d4 | air |  |
| 5 | infinity | 0.2 | air | stop |
| 6 | 10.497 | 1.5 | 1.620411 / 60.3 | element 3 |
| 7 | 91.154 | 0.1 | air |  |
| 8 | 6.413 | 2.05 | 1.788001 / 47.4 | element 4, asphere |
| 9 | -27.354 | 1.5 | 2.0033 / 28.3 | element 5 |
| 10 | 5.137 | 0.5 | air |  |
| 11 | 24.649 | 1.2 | 1.834 / 37.2 | element 6 |
| 12 | -22.165 | d12 | air |  |
| 13 | 15.118 | 1.6 | 1.51633 / 64.1 | element 7 |
| 14 | -112.01 | d14 | air |  |
| 15 | infinity | 1 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.31424 | 6.16883E-04 | 3.1684E-06 | 1.01182E-08 | -3.58477E-10 |
| 8 | -2.76663 | 1.25488E-03 | -1.10959E-05 | 3.02464E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.051 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 14.14 | mm | 0.0566 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 24.35 | mm | 0.0974 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
