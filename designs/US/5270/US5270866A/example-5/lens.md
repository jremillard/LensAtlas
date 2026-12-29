# Zoom lens, 9 elements, 100 to 188.9 mm, f/4.1 to 5.8

- lens: US5270866A/example-5
- source: US5270866A
- example: Example 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 188.9
- f_number: 4.1 to 5.8
- half_field_deg: 31 to 17.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 9 elements with
spherical surfaces only. The focal length is 100 to 188.9 mm at f/4.1 to 5.8, with a half field of
31 to 17.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4.1 | 31 | 51.64 | 24.41 | 60.419573 |
| 2 | 138.9 | not given | not given | 26.12 | 13.87 | 96.455268 |
| 3 | 188.9 | 5.8 | 17.65 | 2.13 | 24.63 | 109.654938 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.88 | 4.72 | 1.744 / 44.7 | element 1 |
| 2 | 37.82 | 14.15 | air |  |
| 3 | -351.29 | 3.61 | 1.744 / 44.7 | element 2 |
| 4 | 125.28 | 1.58 | air |  |
| 5 | 62.2 | 7.58 | 1.72825 / 28.5 | element 3 |
| 6 | 195.62 | d6 | air |  |
| 7 | 53.59 | 8.42 | 1.60311 / 60.7 | element 4 |
| 8 | -483.42 | 5.56 | air |  |
| 9 | 41.84 | 10 | 1.51633 / 64.1 | element 5 |
| 10 | 217.79 | 1.76 | air |  |
| 11 | -153.24 | 9.07 | 1.80518 / 25.4 | element 6 |
| 12 | 38.84 | 2.68 | air |  |
| 13 | 148.32 | 5.56 | 1.72825 / 28.5 | element 7 |
| 14 | -84.29 | d14 | air |  |
| 15 | -281.49 | 9.88 | 1.6398 / 34.5 | element 8 |
| 16 | -68.06 | 3.89 | air |  |
| 17 | -54.06 | 4.17 | 1.60311 / 60.7 | element 9 |
| 18 | -5803.5 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 138.9 | mm | 0.556 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 188.9 | mm | 0.756 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
