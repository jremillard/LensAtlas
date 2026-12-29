# Zoom lens, 12 elements, 1 to 5.53 mm, f/1.25 to 1.75

- lens: US4854681A/example-1
- source: US4854681A
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.53
- f_number: 1.25 to 1.75
- half_field_deg: 23.05 to 4.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 12 elements with
spherical surfaces only. The focal length is 1 to 5.53 mm at f/1.25 to 1.75, with a half field of
23.05 to 4.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d13 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.25 | 23.05 | 0.19 | 2.43 | 0.339 | 0.936 | 0.205386 |
| 2 | 1.713 | not given | not given | 1.254 | 1.366 | 1.04 | 0.235 | 0.205446 |
| 3 | 5.53 | 1.75 | 4.4 | 2.231 | 0.39 | 0.126 | 1.149 | 0.206735 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.956 | 0.17 | 1.80518 / 25.4 | element 1 |
| 2 | 3.245 | 0.851 | 1.60311 / 60.7 | element 2 |
| 3 | -31.949 | 0.016 | air |  |
| 4 | 3.867 | 0.446 | 1.6968 / 55.5 | element 3 |
| 5 | 29.817 | d5 | air |  |
| 6 | -48.47 | 0.106 | 1.7725 / 49.6 | element 4 |
| 7 | 1.593 | 0.329 | air |  |
| 8 | -1.856 | 0.106 | 1.6968 / 55.5 | element 5 |
| 9 | 1.538 | 0.276 | 1.84666 / 23.9 | element 6 |
| 10 | 15.081 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 5.602 | 0.478 | 1.51633 / 64.1 | element 7 |
| 13 | -3.808 | d13 | air |  |
| 14 | 2.912 | 0.425 | 1.7432 / 49.3 | element 8 |
| 15 | -19.94 | 0.177 | air |  |
| 16 | -3.039 | 0.106 | 1.84666 / 23.9 | element 9 |
| 17 | 15.491 | 0.016 | air |  |
| 18 | 2.443 | 0.446 | 1.6968 / 55.5 | element 10 |
| 19 | -15.046 | 0.687 | air |  |
| 20 | 1.649 | 0.117 | 1.80518 / 25.4 | element 11 |
| 21 | 0.967 | 0.463 | air |  |
| 22 | 1.542 | 0.531 | 1.7725 / 49.6 | element 12 |
| 23 | -9.172 | 0.319 | air |  |
| 24 | infinity | 0.585 | 1.51633 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 1.713 | mm | 0.00685 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 5.53 | mm | 0.0221 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
