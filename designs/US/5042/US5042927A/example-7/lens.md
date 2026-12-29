# Zoom lens, 10 elements, 83.2 to 192.94 mm

- lens: US5042927A/example-7
- source: US5042927A
- example: Example 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 83.2 to 192.94
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 83.2 to 192.94 mm. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d7 | d10 | d13 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 83.2 | not given | not given | 1.99 | 25.94 | 0.57 | 20.1 | 40.157643 |
| 2 | 135.05 | not given | not given | 26.99 | 16.9 | 9.6 | 11.07 | 49.213996 |
| 3 | 192.94 | not given | not given | 40.32 | 6.84 | 19.67 | 1 | 59.390691 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.19 | 1.8 | 1.80518 / 25.4 | element 1 |
| 2 | 38.99 | 0.43 | air |  |
| 3 | 43.24 | 5.3 | 1.60311 / 60.7 | element 2 |
| 4 | -336.73 | d4 | air |  |
| 5 | -47.51 | 1.1 | 1.8061 / 40.9 | element 3 |
| 6 | 28.75 | 3 | 1.80518 / 25.4 | element 4 |
| 7 | 1309.64 | d7 | air |  |
| 8 | -116.99 | 1.1 | 1.84666 / 23.9 | element 5 |
| 9 | 91 | 4.5 | 1.60311 / 60.7 | element 6 |
| 10 | -29.97 | d10 | air |  |
| 11 | 31.19 | 5.8 | 1.53172 / 48.9 | element 7 |
| 12 | -32.04 | 1 | 1.834 / 37.2 | element 8 |
| 13 | -105.71 | d13 | air |  |
| 14 | -121.38 | 2.8 | 1.80518 / 25.4 | element 9 |
| 15 | -28.71 | 1.1 | air |  |
| 16 | -26.73 | 1.2 | 1.7725 / 49.6 | element 10 |
| 17 | 40.08 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 83.2 | mm | 0.333 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 135.05 | mm | 0.54 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 192.94 | mm | 0.772 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
