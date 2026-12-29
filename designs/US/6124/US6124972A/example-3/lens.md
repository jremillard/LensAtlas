# Zoom lens, 14 elements, 75.99 to 291.99 mm, f/4.05 to 5.75

- lens: US6124972A/example-3
- source: US6124972A
- example: Example 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 75.99 to 291.99
- f_number: 4.05 to 5.75
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having an image stabilizing
function". It has 14 elements with spherical surfaces only. The focal length is 75.99 to 291.99 mm
at f/4.05 to 5.75. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d18 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 75.99 | 4.05 | not given | 4 | 38.88 | 4 | 20.43 | 19.05 | 40.352525 |
| 2 | 135 | not given | not given | 29.99 | 24.09 | 12.96 | 13 | 15.18 | 57.472665 |
| 3 | 291.99 | 5.75 | not given | 59 | 2.48 | 28.08 | 13.16 | 2.99 | 76.023648 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.35 | 2.8 | 1.80518 / 25.4 | element 1 |
| 2 | 61.27 | 7.3 | 1.51633 / 64.2 | element 2 |
| 3 | -757.11 | 0.2 | air |  |
| 4 | 313.6 | 3.6 | 1.48749 / 70.2 | element 3 |
| 5 | -481.24 | d5 | air |  |
| 6 | -114.27 | 1.5 | 1.7725 / 49.6 | element 4 |
| 7 | 146.02 | 2.5 | air |  |
| 8 | -71.58 | 1.5 | 1.60311 / 60.7 | element 5 |
| 9 | 41.03 | 3.3 | 1.84666 / 23.8 | element 6 |
| 10 | 109.42 | d10 | air |  |
| 11 | 127.6 | 3.6 | 1.48749 / 70.2 | element 7 |
| 12 | -84.87 | 0.2 | air |  |
| 13 | 42.12 | 5.3 | 1.51633 / 64.2 | element 8 |
| 14 | -76.46 | 1.5 | 1.834 / 37.2 | element 9 |
| 15 | 1363.46 | 2 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | -65.36 | 2.5 | 1.51633 / 64.2 | element 10 |
| 18 | -78.94 | d18 | air |  |
| 19 | 76.31 | 4.1 | 1.6968 / 55.5 | element 11 |
| 20 | -43.97 | 1.7 | air |  |
| 21 | -38.11 | 1.5 | 1.84666 / 23.8 | element 12 |
| 22 | -111.62 | d22 | air |  |
| 23 | -58.91 | 1.5 | 1.7725 / 49.6 | element 13 |
| 24 | 35.27 | 3 | air |  |
| 25 | 44.47 | 3.7 | 1.74077 / 27.8 | element 14 |
| 26 | -473.11 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 75.99 | mm | 0.304 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 291.99 | mm | 1.17 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
