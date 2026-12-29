# Zoom lens, 10 elements, 10.3 to 29.1 mm, f/2.5 to 2.32

- lens: US5103343A/example-3
- source: US5103343A
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 29.1
- f_number: 2.5 to 2.32
- half_field_deg: 21.22 to 7.83
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Variable magnification lens of rear focus
type". It has 10 elements with spherical surfaces only. The focal length is 10.3 to 29.1 mm at f/2.5
to 2.32, with a half field of 21.22 to 7.83 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 2.5 | 21.22 | 2.41 | 11.39 | 3.41 | 1.8 | 5.586047 |
| 2 | 21.71 | not given | not given | 8.46 | 5.34 | 2.03 | 3.18 | 5.586134 |
| 3 | 29.1 | 2.32 | 7.83 | 12.29 | 1.52 | 4.81 | 0.4 | 5.584338 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.661 | 1.2 | 1.80518 / 25.4 | element 1 |
| 2 | 24.066 | 3.8 | 1.60311 / 60.7 | element 2 |
| 3 | -91.735 | 0.15 | air |  |
| 4 | 18.137 | 2.8 | 1.83481 / 42.7 | element 3 |
| 5 | 50.183 | d5 | air |  |
| 6 | -2132.657 | 0.8 | 1.7725 / 49.6 | element 4 |
| 7 | 6.976 | 2.29 | air |  |
| 8 | -502.571 | 0.8 | 1.816 / 49.6 | element 5 |
| 9 | 13.652 | 0.15 | air |  |
| 10 | 10.393 | 1.8 | 1.84666 / 23.9 | element 6 |
| 11 | 35.684 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 50.451 | 2 | 1.834 / 37.2 | element 7 |
| 14 | -20.393 | 0.15 | air |  |
| 15 | 7.388 | 2.5 | 1.62299 / 58.1 | element 8 |
| 16 | -9776.203 | 0.31 | air |  |
| 17 | -50.802 | 2.8 | 1.84666 / 23.9 | element 9 |
| 18 | 6.361 | 2.13 | air |  |
| 19 | 21.139 | 2 | 1.71299 / 53.8 | element 10 |
| 20 | -22.616 | d20 | air |  |
| 21 | infinity | 6 | 1.51633 / 64.1 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.597 | mm | 0.0224 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 21.71 | mm | 0.0868 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.597 | mm | 0.0224 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.597 | mm | 0.0224 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
