# Zoom lens, 9 elements, 35.7 to 77.1 mm, f/3.5 to 6

- lens: US5182671A/example-1
- source: US5182671A
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.7 to 77.1
- f_number: 3.5 to 6
- half_field_deg: 31.2 to 15.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Variable magnification optical system having
a capability of stabilizing the image". It has 9 elements with spherical surfaces only. The focal
length is 35.7 to 77.1 mm at f/3.5 to 6, with a half field of 31.2 to 15.65 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 35.7 | 3.5 | 31.2 | 25.99 | 7.7 | 22.522707 |
| 2 | 49.6 | not given | not given | 15.99 | 4.62 | 35.571087 |
| 3 | 77.1 | 6 | 15.65 | 0.8 | 3.72 | 51.60068 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.45 | 2 | 1.744 / 44.8 | element 1 |
| 2 | 16.78 | 8.36 | air |  |
| 3 | -193.31 | 1.7 | 1.744 / 44.8 | element 2 |
| 4 | 73.59 | 0.15 | air |  |
| 5 | 25.41 | 3.8 | 1.72825 / 28.5 | element 3 |
| 6 | 57.53 | d6 | air |  |
| 7 | 22.71 | 3.2 | 1.60311 / 60.7 | element 4 |
| 8 | -88.82 | 0.36 | air |  |
| 9 | 16.93 | 2.8 | 1.51633 / 64.1 | element 5 |
| 10 | 55.08 | 1.12 | air |  |
| 11 | -72.31 | 2.65 | 1.84666 / 23.9 | element 6 |
| 12 | 15.21 | 0.88 | air |  |
| 13 | 28.77 | 3.5 | 1.72825 / 28.5 | element 7 |
| 14 | -31.59 | d14 | air |  |
| 15 | -42.12 | 2.05 | 1.58347 / 30.2 | element 8 |
| 16 | -15.99 | 1.29 | air |  |
| 17 | -19.01 | 1 | 1.65844 / 50.9 | element 9 |
| 18 | 42.92 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.7 | mm | 0.143 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 49.6 | mm | 0.198 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 77.1 | mm | 0.308 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints the two values in the opposite order to the focal lengths.
