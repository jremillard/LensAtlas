# Zoom lens, 8 elements, 100 to 212.7 mm, f/4.1 to 5.8

- lens: US5270866A/example-6
- source: US5270866A
- example: Example 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 212.7
- f_number: 4.1 to 5.8
- half_field_deg: 30.85 to 15.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 8 elements and 2
aspheric surfaces. The focal length is 100 to 212.7 mm at f/4.1 to 5.8, with a half field of 30.85
to 15.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d15 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4.1 | 30.85 | 52.67 | 10.64 | 76.668017 |
| 2 | 138.9 | not given | not given | 29.47 | 12.68 | 97.810367 |
| 3 | 212.7 | 5.8 | 15.7 | 2.2 | 25.87 | 111.854461 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -374.12 | 3.78 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 50.9 | 5.47 | air | asphere |
| 3 | 62.4 | 10.29 | 1.80518 / 25.4 | element 2 |
| 4 | 141.99 | d4 | air |  |
| 5 | 62 | 15.14 | 1.60311 / 60.7 | element 3 |
| 6 | -185.58 | 0.48 | air |  |
| 7 | 38.74 | 14.17 | 1.60311 / 60.7 | element 4 |
| 8 | 261.41 | 1.08 | air |  |
| 9 | -1584.44 | 8.47 | 1.84666 / 23.9 | element 5 |
| 10 | 31.16 | 4.41 | air |  |
| 11 | 56.65 | 7.63 | 1.6668 / 33 | element 6 |
| 12 | -218.25 | d12 | air |  |
| 13 | -38.16 | 3.47 | 1.7859 / 44.2 | element 7 |
| 14 | 67.74 | 8.7 | 1.58347 / 30.2 | element 8 |
| 15 | -45.96 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.89E-07 | -1.777E-11 | 3.759E-15 | -1.143E-19 |
| 2 | 0 | 2.448E-07 | 2.527E-11 | 5.55E-15 | -2.517E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 138.9 | mm | 0.556 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 212.7 | mm | 0.851 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 14 is printed as -67.74 and taken as 67.74. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
