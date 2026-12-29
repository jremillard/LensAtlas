# Zoom lens, 8 elements, 39.15 to 104.75 mm, f/4.1 to 8.26

- lens: US5574599A/example-3
- source: US5574599A
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.15 to 104.75
- f_number: 4.1 to 8.26
- half_field_deg: 28.95 to 11.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and zooming method". It has 8
elements with spherical surfaces only. The focal length is 39.15 to 104.75 mm at f/4.1 to 8.26, with
a half field of 28.95 to 11.65 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 39.15 | 4.1 | 28.95 | 20.09 | 11.21 | 18.914551 |
| 2 | 50.01 | not given | not given | 13.07 | 10.43 | 25.80819 |
| 3 | 104.75 | 8.26 | 11.65 | 0.8 | 5.85 | 64.676531 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -159.966 | 1.3 | 1.7859 / 44.2 | element 1 |
| 2 | 20.336 | 2.35 | air |  |
| 3 | 23.7 | 3.2 | 1.80518 / 25.4 | element 2 |
| 4 | 64.799 | d4 | air |  |
| 5 | 24.353 | 3.4 | 1.48749 / 70.2 | element 3 |
| 6 | -57.202 | 0.15 | air |  |
| 7 | 17.397 | 2.5 | 1.51633 / 64.2 | element 4 |
| 8 | 72.203 | 0.7 | air |  |
| 9 | -77.604 | 5.87 | 1.84666 / 23.9 | element 5 |
| 10 | 17.779 | 0.68 | air |  |
| 11 | 38.717 | 5.11 | 1.76182 / 26.5 | element 6 |
| 12 | -38.717 | d12 | air |  |
| 13 | -37.892 | 2.5 | 1.62004 / 36.3 | element 7 |
| 14 | -23.128 | 7.13 | air |  |
| 15 | -18.594 | 1.25 | 1.713 / 53.8 | element 8 |
| 16 | -83.629 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.15 | mm | 0.157 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 50.01 | mm | 0.2 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 104.75 | mm | 0.419 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
