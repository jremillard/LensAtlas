# Zoom lens, 4 elements, 39.22 to 67.7 mm, f/5.7 to 9.8

- lens: US5305148A/example-9
- source: US5305148A
- example: Example 9, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.22 to 67.7
- f_number: 5.7 to 9.8
- half_field_deg: 28.8 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact varifocal lens". It has 4 elements
and one aspheric surface. The focal length is 39.22 to 67.7 mm at f/5.7 to 9.8, with a half field of
28.8 to 17.7 degrees. The table gives 3 positions.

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
| 1 | 39.22 | 5.7 | 28.8 | 10.94 | 19.89 | 8.424262 |
| 2 | 52.32 | not given | not given | 11.53 | 14.04 | 21.96622 |
| 3 | 67.7 | 9.8 | 17.7 | 11.21 | 10.3 | 37.257066 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.81 | 1.5 | 1.58306 / 30.2 | element 1, asphere |
| 2 | 12.95 | d2 | air |  |
| 3 | 139.45 | 3 | 1.497 / 81.6 | element 2 |
| 4 | -14.63 | 1.5 | air |  |
| 5 | infinity | 4 | air | stop |
| 6 | -41.42 | 2 | 1.49171 / 57.4 | element 3 |
| 7 | -31.2 | d7 | air |  |
| 8 | -19.1 | 1.7 | 1.71299 / 53.8 | element 4 |
| 9 | -193.6 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.4E-05 | -3.72E-07 | -2.79E-09 | -3.93E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.22 | mm | 0.157 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 52.32 | mm | 0.209 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 67.7 | mm | 0.271 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
