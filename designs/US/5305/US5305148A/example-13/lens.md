# Zoom lens, 4 elements, 39.3 to 67.6 mm, f/7 to 11.5

- lens: US5305148A/example-13
- source: US5305148A
- example: Example 13, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 67.6
- f_number: 7 to 11.5
- half_field_deg: 28.85 to 17.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact varifocal lens". It has 4 elements
and 2 aspheric surfaces. The focal length is 39.3 to 67.6 mm at f/7 to 11.5, with a half field of
28.85 to 17.75 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d7 | d9 |
|---|---|---|---|---|---|---|
| 1 | 39.3 | 7 | 28.85 | 12.83 | 15.37 | 12.035141 |
| 2 | 49.09 | not given | not given | 11.27 | 11.73 | 21.488603 |
| 3 | 67.6 | 11.5 | 17.75 | 8.63 | 7.82 | 38.495601 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -44.33 | 1.2 | 1.58306 / 30.2 | element 1, asphere |
| 2 | -456.87 | d2 | air |  |
| 3 | 29.92 | 4 | 1.497 / 81.6 | element 2 |
| 4 | -29.45 | 2.43 | air |  |
| 5 | infinity | 5.05 | air | stop |
| 6 | -98 | 3 | 1.49171 / 57.4 | element 3 |
| 7 | -30.95 | d7 | air | asphere |
| 8 | -48.36 | 2 | 1.7859 / 44.2 | element 4 |
| 9 | 45.85 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -2.613E-05 | -8.468E-09 | 6.892E-11 |
| 7 | 0 | 2.485E-05 | 2.161E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Example 13 in text.md |
| f_2 | focal length | position 2 | 49.09 | mm | 0.196 | printed | lens table of Example 13 in text.md |
| f_3 | focal length | position 3 | 67.6 | mm | 0.27 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
