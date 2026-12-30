# Zoom lens, 3 elements, 39.2 to 67.75 mm, f/6.72 to 11.6

- lens: US5305148A/example-2
- source: US5305148A
- example: Example 2, in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.2 to 67.75
- f_number: 6.72 to 11.6
- half_field_deg: 28.9 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact varifocal lens". It has 3 elements
and one aspheric surface. The focal length is 39.2 to 67.75 mm at f/6.72 to 11.6, with a half field
of 28.9 to 17.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|---|
| 1 | 39.2 | 6.72 | 28.9 | 9.07 | 23.84 | 9.324001 |
| 2 | 50.83 | not given | not given | 9.36 | 18.66 | 21.471887 |
| 3 | 67.75 | 11.6 | 17.7 | 8.98 | 14.5 | 38.571561 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.13 | 1.5 | 1.58306 / 30.2 | element 1, asphere |
| 2 | 14.7 | d2 | air |  |
| 3 | 116.65 | 3 | 1.497 / 81.6 | element 2 |
| 4 | -13.23 | d4 | air |  |
| 5 | -16.86 | 1.7 | 1.51633 / 64.1 | element 3 |
| 6 | 189.97 | d6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -9.28E-05 | 1.78E-07 | -2.65E-08 | 2.12E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.2 | mm | 0.157 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 50.83 | mm | 0.203 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 67.75 | mm | 0.271 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 2 is printed as 14.07 and taken as 14.7. As printed, the
  focal length does not follow from the table. A program tried every single wrong digit, lost sign
  and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
