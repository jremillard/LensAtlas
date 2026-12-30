# Zoom lens, 11 elements, 102 to 195 mm, f/5.7

- lens: US4673258A/embodiment-8
- source: US4673258A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102 to 195
- f_number: 5.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Ultra compact zoom lens system". It
has 11 elements with spherical surfaces only. The focal length is 102 to 195 mm at f/5.7. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d17 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 102 | 5.7 | not given | 2.5 | 24 | 29.734 | 36.430033 |
| 2 | 150 | 5.7 | not given | 36.594 | 9.5 | 16.148 | 50.013121 |
| 3 | 195 | 5.7 | not given | 60.512 | 4 | 3.1 | 63.06017 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.373 | 2 | 1.84666 / 23.88 | element 1 |
| 2 | 58.973 | 3.5 | 1.618 / 63.45 | element 2 |
| 3 | 488.563 | 0.15 | air |  |
| 4 | 55.294 | 2.5 | 1.618 / 63.45 | element 3 |
| 5 | 66.038 | d5 | air |  |
| 6 | -73.867 | 1.5 | 1.62041 / 60.29 | element 4 |
| 7 | 55.236 | 0.436 | air |  |
| 8 | 54.613 | 2.5 | 1.80518 / 25.43 | element 5 |
| 9 | 124.396 | d9 | air |  |
| 10 | 82.422 | 1.888 | 1.61762 / 52.7 | element 6 |
| 11 | -101.898 | 0.15 | air |  |
| 12 | 41.437 | 2.162 | 1.61762 / 52.7 | element 7 |
| 13 | 1153.747 | 0.642 | air |  |
| 14 | -123.026 | 4.036 | 1.80518 / 25.43 | element 8 |
| 15 | 41.513 | 5.056 | air |  |
| 16 | 108.871 | 2.198 | 1.62588 / 35.7 | element 9 |
| 17 | -58.09 | d17 | air |  |
| 18 | -95.262 | 3 | 1.64769 / 31.23 | element 10 |
| 19 | -29.916 | 1.767 | air |  |
| 20 | -27.9 | 1.8 | 1.7425 / 52.51 | element 11 |
| 21 | 128.009 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102 | mm | 0.408 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
