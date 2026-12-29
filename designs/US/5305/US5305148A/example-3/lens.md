# Zoom lens, 4 elements, 39.2 to 68 mm, f/7.93 to 13.43

- lens: US5305148A/example-3
- source: US5305148A
- example: Example 3, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.2 to 68
- f_number: 7.93 to 13.43
- half_field_deg: 30.86 to 17.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact varifocal lens". It has 4 elements
and one aspheric surface. The focal length is 39.2 to 68 mm at f/7.93 to 13.43, with a half field of
30.86 to 17.71 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d4 | d8 |
|---|---|---|---|---|---|---|
| 1 | 39.2 | 7.93 | 30.865 | 10.98 | 26.53 | 8.10171 |
| 2 | 56.25 | not given | not given | 10.52 | 14.87 | 29.212812 |
| 3 | 68 | 13.43 | 17.715 | 9.98 | 10.52 | 43.017027 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.65 | 1.2 | 1.58376 / 30.2 | element 1, asphere |
| 2 | 17.74 | d2 | air |  |
| 3 | 49.25 | 3 | 1.48749 / 70.2 | element 2 |
| 4 | -16.73 | d4 | air |  |
| 5 | -649.37 | 3.5 | 1.56384 / 60.7 | element 3 |
| 6 | -27.38 | 3.91 | air |  |
| 7 | -19.55 | 2 | 1.70154 / 41.2 | element 4 |
| 8 | 74.79 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -6.26E-05 | -2.65E-07 | 4.89E-09 | -5.5E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.2 | mm | 0.157 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 56.25 | mm | 0.225 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts the stop on the image side of the second lens group; it moves with that group
  It does not say at what distance, so surface 6 next to it is used.
