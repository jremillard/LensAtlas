# Zoom lens, 3 elements, 36.19 to 67.75 mm, f/5.8 to 9.8

- lens: US5305148A/example-7
- source: US5305148A
- example: Example 7, in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.19 to 67.75
- f_number: 5.8 to 9.8
- half_field_deg: 30.9 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact varifocal lens". It has 3 elements
and one aspheric surface. The focal length is 36.19 to 67.75 mm at f/5.8 to 9.8, with a half field
of 30.9 to 17.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d5 | d7 |
|---|---|---|---|---|---|---|
| 1 | 36.19 | 5.8 | 30.9 | 9.95 | 23.89 | 5.737933 |
| 2 | 49.67 | not given | not given | 10.67 | 17.6 | 19.221056 |
| 3 | 67.75 | 9.8 | 17.7 | 10.72 | 13.3 | 36.887785 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.25 | 1.5 | 1.80518 / 25.4 | element 1, asphere |
| 2 | 23.29 | d2 | air |  |
| 3 | 43.92 | 3 | 1.48749 / 70.2 | element 2 |
| 4 | -15.68 | 2.52 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -16.03 | 1.7 | 1.7432 / 49.3 | element 3 |
| 7 | -74.39 | d7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.17E-05 | -6.66E-08 | -3.94E-09 | 1.74E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.19 | mm | 0.145 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 49.67 | mm | 0.199 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 67.75 | mm | 0.271 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
