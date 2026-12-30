# Zoom lens, 5 elements, 36.16 to 101.98 mm, f/4.6 to 8.8

- lens: US5365376A/example-7
- source: US5365376A
- example: Example 7, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.16 to 101.98
- f_number: 4.6 to 8.8
- half_field_deg: 30.9 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 5 elements and 3 aspheric
surfaces. The focal length is 36.16 to 101.98 mm at f/4.6 to 8.8, with a half field of 30.9 to 12
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d5 | d7 | d11 |
|---|---|---|---|---|---|---|---|
| 1 | 36.16 | 4.6 | 30.9 | 10.7 | 1.5 | 17.52 | 6.829852 |
| 2 | 64.09 | not given | not given | 10.41 | 1.78 | 6.72 | 34.02036 |
| 3 | 101.98 | 8.8 | 12 | 9.69 | 2.5 | 0.95 | 70.188439 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.178 | 1.5 | 1.6968 / 55.5 | element 1, asphere |
| 2 | 16.755 | d2 | air |  |
| 3 | infinity | 1 | air | stop |
| 4 | 48.333 | 5 | 1.43387 / 95.1 | element 2 |
| 5 | -12.72 | d5 | air | asphere |
| 6 | -26.023 | 1.5 | 1.85026 / 32.3 | element 3 |
| 7 | -28.37 | d7 | air |  |
| 8 | -114.508 | 4 | 1.54814 / 45.8 | element 4 |
| 9 | -30.116 | 4.64 | air | asphere |
| 10 | -17.252 | 1.7 | 1.7725 / 49.6 | element 5 |
| 11 | 142.249 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.1428E-05 | -2.07199E-07 | -1.80897E-09 | 0 |
| 5 | 0 | 5.11587E-05 | 1.7122E-07 | 0 | 0 |
| 9 | 0 | -2.85035E-05 | 1.3479E-08 | -1.88032E-10 | -3.14063E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.16 | mm | 0.145 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 64.09 | mm | 0.256 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 101.98 | mm | 0.408 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
