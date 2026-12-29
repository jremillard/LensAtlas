# Zoom lens, 11 elements, 1 to 15.67 mm, f/1.65 to 2.61

- lens: US6084722A/example-7
- source: US6084722A
- example: Example 7, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 15.67
- f_number: 1.65 to 2.61
- half_field_deg: 27.95 to 1.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type and image pickup
apparatus". It has 11 elements and 2 aspheric surfaces. The focal length is 1 to 15.67 mm at f/1.65
to 2.61, with a half field of 27.95 to 1.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d21 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 27.95 | 0.16 | 6.89 | 1.88 | 0.71 | 0.2257497 |
| 2 | 7.14 | not given | not given | 5.7 | 1.35 | 0.96 | 1.63 | 0.2202986 |
| 3 | 15.67 | 2.61 | 1.95 | 6.76 | 0.29 | 1.91 | 0.68 | 0.2024867 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.286 | 0.3 | 1.84666 / 23.8 | element 1 |
| 2 | 7.089 | 0.99 | 1.603112 / 60.6 | element 2 |
| 3 | -64.08 | 0.04 | air |  |
| 4 | 5.945 | 0.57 | 1.696797 / 55.5 | element 3 |
| 5 | 12.402 | d5 | air |  |
| 6 | 8.319 | 0.16 | 1.882997 / 40.8 | element 4 |
| 7 | 1.448 | 0.65 | air |  |
| 8 | -3.89 | 0.14 | 1.882997 / 40.8 | element 5 |
| 9 | 13.594 | 0.11 | air |  |
| 10 | 3.756 | 0.58 | 1.84666 / 23.8 | element 6 |
| 11 | -5.75 | 0.06 | air |  |
| 12 | -5.488 | 0.14 | 1.772499 / 49.6 | element 7 |
| 13 | 105.582 | d13 | air |  |
| 14 | infinity | 3.44 | air | stop |
| 15 | 6.417 | 0.62 | 1.583126 / 59.4 | element 8, asphere |
| 16 | -188.712 | d16 | air |  |
| 17 | 13.312 | 0.53 | 1.48749 / 70.2 | element 9 |
| 18 | -10.652 | 0.03 | air |  |
| 19 | 6.778 | 0.18 | 1.84666 / 23.8 | element 10 |
| 20 | 3.125 | 0.92 | 1.583126 / 59.4 | element 11 |
| 21 | -11.096 | d21 | air | asphere |
| 22 | infinity | 0.35 | 1.51633 / 64.1 |  |
| 23 | infinity | 0.71 | air |  |
| 24 | infinity | 0.24 | 1.55 / 60 |  |
| 25 | infinity | 3.54 | 1.58913 / 61.2 |  |
| 26 | infinity | 0.43 | 1.52 / 64 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 3.91048 | -4.20704E-03 | 2.16379E-04 | -1.72108E-04 | 2.12944E-05 |
| 21 | -18.2864 | -1.79172E-03 | 1.21802E-03 | -7.12457E-04 | 1.33368E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 7.14 | mm | 0.0286 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 15.67 | mm | 0.0627 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 15.7831). The
  patent prints spaces for this position that do not give them.
