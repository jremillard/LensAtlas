# Zoom lens, 4 elements, 36.22 to 67.54 mm, f/5.8 to 11

- lens: US5305148A/example-4
- source: US5305148A
- example: Example 4, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.22 to 67.54
- f_number: 5.8 to 11
- half_field_deg: 30.85 to 17.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact varifocal lens". It has 4 elements
and 3 aspheric surfaces. The focal length is 36.22 to 67.54 mm at f/5.8 to 11, with a half field of
30.85 to 17.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 5. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d5 | d7 |
|---|---|---|---|---|---|---|
| 1 | 36.22 | 5.8 | 30.85 | 9.63 | 30.31 | 5.161386 |
| 2 | 49.64 | not given | not given | 10.4 | 22.28 | 20.656079 |
| 3 | 67.54 | 11 | 17.75 | 10.73 | 16.83 | 41.045989 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -41.3 | 1.2 | 1.49171 / 57.4 | element 1, asphere |
| 2 | 73.77 | d2 | air |  |
| 3 | 24.09 | 1 | 1.58306 / 30.2 | element 2 |
| 4 | 13.01 | 3 | 1.49171 / 57.4 | element 3 |
| 5 | -18.63 | d5 | air | asphere |
| 6 | -17.97 | 2 | 1.49171 / 57.4 | element 4, asphere |
| 7 | 163.62 | d7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -5.69E-05 | -5.69E-08 |
| 5 | 0 | 1.54E-05 | 1.81E-07 |
| 6 | 0 | -1.39E-06 | -1.75E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.22 | mm | 0.145 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 49.64 | mm | 0.199 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 67.54 | mm | 0.27 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts the stop on the image side of the second lens group; it moves with that group
  It does not say at what distance, so surface 5 next to it is used.
