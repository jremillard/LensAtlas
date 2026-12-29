# Zoom lens, 15 elements, 76.72 to 291.89 mm

- lens: US6124972A/example-8
- source: US6124972A
- example: Example 8, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 76.72 to 291.89
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having an image stabilizing
function". It has 15 elements with spherical surfaces only. The focal length is 76.72 to 291.89 mm.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d21 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 76.72 | not given | not given | 3.5 | 37 | 40.6 | 9.7 | 39.558752 |
| 2 | 135 | not given | not given | 28.15 | 21.31 | 40.85 | 8.4 | 56.300016 |
| 3 | 291.89 | not given | not given | 58.5 | 2 | 52.2 | 2 | 70.599937 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.63 | 2.8 | 1.80518 / 25.4 | element 1 |
| 2 | 65.89 | 6.8 | 1.51633 / 64.2 | element 2 |
| 3 | 1548.89 | 0.2 | air |  |
| 4 | 207.11 | 4.2 | 1.48749 / 70.2 | element 3 |
| 5 | -337.94 | d5 | air |  |
| 6 | -125.77 | 1.5 | 1.7725 / 49.6 | element 4 |
| 7 | 151.03 | 2.8 | air |  |
| 8 | -67.5 | 1.5 | 1.618 / 63.4 | element 5 |
| 9 | 44.49 | 3.4 | 1.84666 / 23.8 | element 6 |
| 10 | 125.21 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 157.7 | 3.7 | 1.48749 / 70.2 | element 7 |
| 13 | -86.24 | 0.2 | air |  |
| 14 | 46.44 | 5.7 | 1.60311 / 60.7 | element 8 |
| 15 | -78.17 | 1.5 | 1.834 / 37.2 | element 9 |
| 16 | 308.7 | d16 | air |  |
| 17 | 159.74 | 4.6 | 1.60311 / 60.7 | element 10 |
| 18 | -35.11 | 1.5 | 1.80518 / 25.4 | element 11 |
| 19 | -118.95 | 0.2 | air |  |
| 20 | 38.8 | 4 | 1.51633 / 64.2 | element 12 |
| 21 | 2284.84 | d21 | air |  |
| 22 | -68.32 | 1.5 | 1.7725 / 49.6 | element 13 |
| 23 | 34.06 | 3.6 | air |  |
| 24 | -162.72 | 1.5 | 1.6968 / 55.5 | element 14 |
| 25 | 98 | 0.2 | air |  |
| 26 | 49.2 | 4.3 | 1.80518 / 25.4 | element 15 |
| 27 | -185.92 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.72 | mm | 0.307 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 291.89 | mm | 1.17 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
