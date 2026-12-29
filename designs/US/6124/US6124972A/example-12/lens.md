# Zoom lens, 14 elements, 36.11 to 102 mm, f/3.6 to 4.6

- lens: US6124972A/example-12
- source: US6124972A
- example: Example 12, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.11 to 102
- f_number: 3.6 to 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having an image stabilizing
function". It has 14 elements with spherical surfaces only. The focal length is 36.11 to 102 mm at
f/3.6 to 4.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 36.11 | 3.6 | not given | 2 | 13.8 | 5.8 | 37.83213 |
| 2 | 70 | not given | not given | 20.54 | 6.16 | 2.99 | 48.298083 |
| 3 | 102 | 4.6 | not given | 28.4 | 1.5 | 2.44 | 53.515779 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.94 | 2.6 | 1.80518 / 25.4 | element 1 |
| 2 | 59.61 | 7.9 | 1.60311 / 60.7 | element 2 |
| 3 | -524.63 | 0.2 | air |  |
| 4 | 43.75 | 6.1 | 1.51633 / 64.2 | element 3 |
| 5 | 168.13 | d5 | air |  |
| 6 | 86.79 | 1.5 | 1.804 / 46.6 | element 4 |
| 7 | 15.28 | 5 | air |  |
| 8 | -36.46 | 1.2 | 1.804 / 46.4 | element 5 |
| 9 | 93 | 0.5 | air |  |
| 10 | 31.16 | 3.8 | 1.80518 / 25.4 | element 6 |
| 11 | -38.98 | 1 | air |  |
| 12 | -26.75 | 1.3 | 1.804 / 46.6 | element 7 |
| 13 | -303.98 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 32.69 | 3.8 | 1.6968 / 55.5 | element 8 |
| 16 | -48.79 | 0.2 | air |  |
| 17 | 30.11 | 2.7 | 1.51633 / 64.2 | element 9 |
| 18 | 128.84 | 2.4 | air |  |
| 19 | -23.2 | 9.5 | 1.80518 / 25.4 | element 10 |
| 20 | 107.11 | 1 | air |  |
| 21 | -195.04 | 3.4 | 1.51742 / 52.4 | element 11 |
| 22 | -20.35 | d22 | air |  |
| 23 | 48.8 | 4.4 | 1.56732 / 42.8 | element 12 |
| 24 | -28.31 | 3 | air |  |
| 25 | -24.34 | 1.6 | 1.834 / 37.2 | element 13 |
| 26 | -39.82 | 2 | air |  |
| 27 | -19.38 | 1.8 | 1.834 / 37.2 | element 14 |
| 28 | -35.59 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.11 | mm | 0.144 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
