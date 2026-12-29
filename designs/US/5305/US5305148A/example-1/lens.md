# Zoom lens, 3 elements, 36.2 to 67.7 mm, f/5.79 to 9.7

- lens: US5305148A/example-1
- source: US5305148A
- example: Example 1, in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 67.7
- f_number: 5.79 to 9.7
- half_field_deg: 30.85 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact varifocal lens". It has 3 elements
and one aspheric surface. The focal length is 36.2 to 67.7 mm at f/5.79 to 9.7, with a half field of
30.85 to 17.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 4. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 5.79 | 30.85 | 9.11 | 25.64 | 6.246728 |
| 2 | 49.64 | not given | not given | 9.43 | 19.04 | 20.228443 |
| 3 | 67.7 | 9.7 | 17.7 | 9.11 | 14.48 | 38.50462 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.1 | 1.5 | 1.58306 / 30.2 | element 1, asphere |
| 2 | 14.69 | d2 | air |  |
| 3 | 115.98 | 3 | 1.497 / 81.6 | element 2 |
| 4 | -13.23 | d4 | air |  |
| 5 | -16.91 | 1.7 | 1.51633 / 64.1 | element 3 |
| 6 | 179.623 | d6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -8.7E-05 | -3.65E-07 | -6.64E-09 | -5.95E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 49.64 | mm | 0.199 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 67.7 | mm | 0.271 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts the stop on the image side of the second lens group; it moves with that group
  It does not say at what distance, so surface 4 next to it is used.
