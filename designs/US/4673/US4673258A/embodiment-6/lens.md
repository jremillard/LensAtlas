# Zoom lens, 10 elements, 102 to 195 mm, f/4.6

- lens: US4673258A/embodiment-6
- source: US4673258A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102 to 195
- f_number: 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Ultra compact zoom lens system". It
has 10 elements with spherical surfaces only. The focal length is 102 to 195 mm at f/4.6. The table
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

| position | focal length | F-number | half field (deg) | d6 | d10 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 102 | 4.6 | not given | 3 | 33.889 | 27.239 | 36.486566 |
| 2 | 150 | 4.6 | not given | 34.772 | 14.99 | 13.816 | 49.910417 |
| 3 | 195 | 4.6 | not given | 59.078 | 3.5 | 1 | 62.7269 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.801 | 2 | 1.84666 / 23.88 | element 1 |
| 2 | 54.645 | 1 | air |  |
| 3 | 54.738 | 5 | 1.618 / 63.45 | element 2 |
| 4 | 564.477 | 0.2 | air |  |
| 5 | 60.158 | 2.5 | 1.618 / 63.45 | element 3 |
| 6 | 82.984 | d6 | air |  |
| 7 | -75.163 | 1.5 | 1.6172 / 54 | element 4 |
| 8 | 66.699 | 0.624 | air |  |
| 9 | 82.014 | 2 | 1.80518 / 25.43 | element 5 |
| 10 | 376.944 | d10 | air |  |
| 11 | -8042.456 | 2.2 | 1.60311 / 60.74 | element 6 |
| 12 | -102.911 | 0.15 | air |  |
| 13 | 69.355 | 4.2 | 1.5168 / 64.12 | element 7 |
| 14 | -29.947 | 0.5 | air |  |
| 15 | -29.148 | 1.1 | 1.80518 / 25.43 | element 8 |
| 16 | -49.778 | d16 | air |  |
| 17 | -175.427 | 3.104 | 1.70055 / 27.58 | element 9 |
| 18 | -32.925 | 0.689 | air |  |
| 19 | -30.754 | 1.8 | 1.7545 / 51.57 | element 10 |
| 20 | 53.683 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102 | mm | 0.408 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
