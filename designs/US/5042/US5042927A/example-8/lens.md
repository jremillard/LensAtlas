# Zoom lens, 11 elements, 82.8 to 193.03 mm

- lens: US5042927A/example-8
- source: US5042927A
- example: Example 8, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.8 to 193.03
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 11 elements with
spherical surfaces only. The focal length is 82.8 to 193.03 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d11 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 82.8 | not given | not given | 1.73 | 23.04 | 0.44 | 19.95 | 39.839213 |
| 2 | 135.18 | not given | not given | 28.9 | 12.99 | 9.72 | 10.67 | 49.125799 |
| 3 | 193.03 | not given | not given | 43.16 | 4.7 | 19.59 | 0.8 | 58.968401 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.55 | 1.8 | 1.80518 / 25.4 | element 1 |
| 2 | 39.55 | 0.44 | air |  |
| 3 | 43.11 | 5 | 1.6516 / 58.8 | element 2 |
| 4 | -885.45 | d4 | air |  |
| 5 | -58.48 | 1 | 1.801 / 35 | element 3 |
| 6 | 23.07 | 1 | air |  |
| 7 | 25.36 | 2.9 | 1.84666 / 23.9 | element 4 |
| 8 | 429.18 | d8 | air |  |
| 9 | -132.23 | 1 | 1.84666 / 23.9 | element 5 |
| 10 | 74.5 | 4.3 | 1.51118 / 51 | element 6 |
| 11 | -26.97 | d11 | air |  |
| 12 | 36.82 | 3.3 | 1.54814 / 45.8 | element 7 |
| 13 | -107.9 | 1.4 | air |  |
| 14 | -30.82 | 1 | 1.84666 / 23.9 | element 8 |
| 15 | -47.37 | 0.15 | air |  |
| 16 | -66.99 | 2.5 | 1.51118 / 51 | element 9 |
| 17 | -35.35 | d17 | air |  |
| 18 | -129.57 | 2.4 | 1.80518 / 25.4 | element 10 |
| 19 | -32.59 | 1 | air |  |
| 20 | -30.77 | 1 | 1.7725 / 49.6 | element 11 |
| 21 | 38.87 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.8 | mm | 0.331 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 135.18 | mm | 0.541 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 193.03 | mm | 0.772 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
