# Zoom lens, 9 elements, 100 to 188.9 mm, f/3.6 to 5.1

- lens: US5270866A/example-1
- source: US5270866A
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 188.9
- f_number: 3.6 to 5.1
- half_field_deg: 31 to 17.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 9 elements with
spherical surfaces only. The focal length is 100 to 188.9 mm at f/3.6 to 5.1, with a half field of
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

| position | focal length | F-number | half field (deg) | d4 | d12 | d18 |
|---|---|---|---|---|---|---|
| 1 | 100 | 3.6 | 31 | 48.87 | 36.71 | 23.52747 |
| 2 | 138.9 | not given | not given | 26.65 | 21.12 | 61.321223 |
| 3 | 188.9 | 5.1 | 17.65 | 2.21 | 19.15 | 87.724665 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 564.61 | 4.72 | 1.744 / 44.7 | element 1 |
| 2 | 53.18 | 6.22 | air |  |
| 3 | 56.79 | 11.82 | 1.72825 / 28.5 | element 2 |
| 4 | 111.01 | d4 | air |  |
| 5 | 61.69 | 11.74 | 1.60311 / 60.7 | element 3 |
| 6 | -670.44 | 0.42 | air |  |
| 7 | 43.08 | 9.96 | 1.51633 / 64.1 | element 4 |
| 8 | 272.08 | 2.51 | air |  |
| 9 | -172.38 | 11.51 | 1.80518 / 25.4 | element 5 |
| 10 | 42.99 | 3.14 | air |  |
| 11 | 125.38 | 7.7 | 1.72825 / 28.5 | element 6 |
| 12 | -89.25 | d12 | air |  |
| 13 | -89.16 | 12.35 | 1.5927 / 35.3 | element 7 |
| 14 | -53.44 | 6.75 | air |  |
| 15 | -49.55 | 3.61 | 1.60311 / 60.7 | element 8 |
| 16 | -84.89 | 6.46 | air |  |
| 17 | -49.4 | 4.17 | 1.60311 / 60.7 | element 9 |
| 18 | -98.91 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 138.9 | mm | 0.556 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 188.9 | mm | 0.756 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
