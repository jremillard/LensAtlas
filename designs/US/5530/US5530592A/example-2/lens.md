# Zoom lens, 12 elements, 1 to 12.65 mm, f/1.65 to 2

- lens: US5530592A/example-2
- source: US5530592A
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.65
- f_number: 1.65 to 2
- half_field_deg: 30 to 2.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 12
elements with spherical surfaces only. The focal length is 1 to 12.65 mm at f/1.65 to 2, with a half
field of 30 to 2.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 30 | 0.21 | 5.96 | 2.91 | 0.353609 |
| 2 | 3.24 | not given | not given | 3.61 | 2.56 | 2.28 | 0.985058 |
| 3 | 12.65 | 2 | 2.6 | 5.88 | 0.29 | 2.91 | 0.352389 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.833 | 0.346 | 1.80518 / 25.4 | element 1 |
| 2 | 6.746 | 1.5 | 1.60311 / 60.7 | element 2 |
| 3 | -38.377 | 0.038 | air |  |
| 4 | 6.039 | 0.73 | 1.6968 / 55.5 | element 3 |
| 5 | 15.975 | d5 | air |  |
| 6 | 7.024 | 0.173 | 1.883 / 40.8 | element 4 |
| 7 | 1.692 | 0.786 | air |  |
| 8 | -3.073 | 0.153 | 1.6968 / 55.5 | element 5 |
| 9 | 2.791 | 0.192 | air |  |
| 10 | 3.248 | 0.423 | 1.84666 / 23.8 | element 6 |
| 11 | -36.211 | d11 | air |  |
| 12 | infinity | 0.288 | air | stop |
| 13 | 7.387 | 0.807 | 1.62588 / 35.7 | element 7 |
| 14 | -2.053 | 0.173 | 1.7725 / 49.6 | element 8 |
| 15 | -13.939 | d15 | air |  |
| 16 | 84.254 | 0.48 | 1.51633 / 64.2 | element 9 |
| 17 | -4.349 | 0.028 | air |  |
| 18 | 8.629 | 0.192 | 1.80518 / 25.4 | element 10 |
| 19 | 2.482 | 0.769 | 1.48749 / 70.2 | element 11 |
| 20 | -22.864 | 0.028 | air |  |
| 21 | 2.808 | 0.538 | 1.48749 / 70.2 | element 12 |
| 22 | 47.595 | 0.769 | air |  |
| 23 | infinity | 0.48 | 1.51633 / 64.2 |  |
| 24 | infinity | 3.461 | 1.60342 / 38 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 3.24 | mm | 0.013 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 12.65 | mm | 0.0506 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
