# Zoom lens, 7 elements, 7.9 to 22.8 mm, f/2.88 to 5.29

- lens: US7589906B2/example-3
- source: US7589906B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.9 to 22.8
- f_number: 2.88 to 5.29
- half_field_deg: 29.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and an image pickup
apparatus including the same". It has 7 elements and 3 aspheric surfaces. The focal length is 7.9 to
22.8 mm at f/2.88 to 5.29, with a half field of 29.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 7.9 | 2.88 | 29.1 | 16.03 | 5.74 | 1.87 | 1.494164 |
| 2 | 19.49 | not given | not given | 2.85 | 6.11 | 9.02 | 1.514036 |
| 3 | 22.8 | 5.29 | not given | 1.54 | 6.18 | 11.08 | 1.538767 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.389 | 1.6 | 1.882997 / 40.8 | element 1 |
| 2 | 6.039 | 1.44 | air | asphere |
| 3 | 9.501 | 2 | 1.84666 / 23.8 | element 2 |
| 4 | 26.526 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 10.55 | 1.82 | 1.80238 / 40.6 | element 3, asphere |
| 7 | 133.792 | 1.51 | 1.92286 / 18.9 | element 4 |
| 8 | 14.577 | 0.48 | air |  |
| 9 | 8.396 | 2.35 | 1.48749 / 70.2 | element 5 |
| 10 | -9.786 | d10 | air |  |
| 11 | -6.069 | 2 | 1.68378 / 31.1 | element 6, asphere |
| 12 | -3.987 | 0.9 | 1.834807 / 42.7 | element 7 |
| 13 | -11.791 | d13 | air |  |
| 14 | infinity | 2.5 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.63008 | 1.21282E-03 | -1.64397E-05 | 3.12136E-07 | -2.90239E-09 |
| 6 | -1.91705 | -1.12797E-04 | -2.09017E-06 | -4.86205E-07 | 1.33694E-08 |
| 11 | 0 | -3.67767E-04 | -1.46352E-04 | 2.15093E-05 | -1.4621E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.9 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 19.49 | mm | 0.078 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 22.8 | mm | 0.0912 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
