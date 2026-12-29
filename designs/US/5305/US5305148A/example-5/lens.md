# Zoom lens, 4 elements, 36.22 to 101.78 mm, f/9.6 to 28.3

- lens: US5305148A/example-5
- source: US5305148A
- example: Example 5, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.22 to 101.78
- f_number: 9.6 to 28.3
- half_field_deg: 30.9 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact varifocal lens". It has 4 elements
and 3 aspheric surfaces. The focal length is 36.22 to 101.78 mm at f/9.6 to 28.3, with a half field
of 30.9 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 6. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d8 |
|---|---|---|---|---|---|---|
| 1 | 36.22 | 9.6 | 30.9 | 11.67 | 31.1 | 5.878659 |
| 2 | 64.5 | not given | not given | 11.63 | 17.45 | 40.246399 |
| 3 | 101.78 | 28.3 | 12 | 11.49 | 11.11 | 85.174567 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -45.16 | 1.2 | 1.49171 / 57.4 | element 1, asphere |
| 2 | 63.18 | d2 | air |  |
| 3 | 26.02 | 1 | 1.58306 / 30.2 | element 2 |
| 4 | 13.46 | 0.1 | air |  |
| 5 | 13.16 | 3 | 1.49171 / 57.4 | element 3 |
| 6 | -19.26 | d6 | air | asphere |
| 7 | -21.47 | 2 | 1.49171 / 57.4 | element 4, asphere |
| 8 | 125.23 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -4E-05 | -1.35E-07 | 0 |
| 6 | 0 | 3.49E-05 | -1.55E-06 | 0 |
| 7 | 0 | 6.23E-09 | -4.55E-07 | 1E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.22 | mm | 0.145 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 64.5 | mm | 0.258 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 101.78 | mm | 0.407 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts the stop on the image side of the second lens group; it moves with that group
  It does not say at what distance, so surface 6 next to it is used.
