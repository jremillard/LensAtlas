# Zoom lens, 13 elements, 1 to 5.583 mm, f/1.45 to 1.95

- lens: US5009492A/example-3
- source: US5009492A
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.583
- f_number: 1.45 to 1.95
- half_field_deg: 24.57 to 4.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 1 to 5.583 mm at f/1.45 to 1.95, with a half field of 24.57 to
4.68 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.45 | 24.565 | 0.1715 | 2.2136 | 0.9631 | 0.681282 |
| 2 | 2.489 | not given | not given | 1.4622 | 0.923 | 0.7564 | 0.888501 |
| 3 | 5.583 | 1.95 | 4.68 | 2.1882 | 0.197 | 1.1658 | 0.480189 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.404 | 0.1506 | 1.80518 / 25.4 | element 1 |
| 2 | 3.484 | 0.6131 | 1.51633 / 64.1 | element 2 |
| 3 | -8.34 | 0.0161 | air |  |
| 4 | 2.766 | 0.398 | 1.65844 / 50.9 | element 3 |
| 5 | 10.898 | d5 | air |  |
| 6 | -27.741 | 0.086 | 1.834 / 37.2 | element 4 |
| 7 | 1.096 | 0.3046 | air |  |
| 8 | -1.523 | 0.086 | 1.51633 / 64.1 | element 5 |
| 9 | 1.523 | 0.2796 | 1.84666 / 23.9 | element 6 |
| 10 | -28.748 | d10 | air |  |
| 11 | 3.494 | 0.2366 | 1.62004 / 36.3 | element 7 |
| 12 | 12.424 | 0.1613 | air |  |
| 13 | infinity | 0.2151 | air | stop |
| 14 | 4.301 | 0.4302 | 1.61484 / 51.2 | element 8 |
| 15 | -2.172 | 0.311 | air |  |
| 16 | -1.47 | 0.1076 | 1.80518 / 25.4 | element 9 |
| 17 | -5.63 | 0.0161 | air |  |
| 18 | 1.451 | 0.3227 | 1.60311 / 60.7 | element 10 |
| 19 | 1.709 | d19 | air |  |
| 20 | 3.293 | 0.086 | 1.84666 / 23.9 | element 11 |
| 21 | 1.726 | 0.13 | air |  |
| 22 | 4.183 | 0.3442 | 1.49831 / 65 | element 12 |
| 23 | -2.428 | 0.0161 | air |  |
| 24 | 1.676 | 0.3872 | 1.60311 / 60.7 | element 13 |
| 25 | -63.708 | 0.5378 | air |  |
| 26 | infinity | 0.6453 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 2.489 | mm | 0.00996 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 5.583 | mm | 0.0223 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
