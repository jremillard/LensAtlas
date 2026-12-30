# Zoom lens, 9 elements, 82.5 to 195 mm, f/3.5 to 4.5

- lens: US4673258A/embodiment-4
- source: US4673258A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.5 to 195
- f_number: 3.5 to 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Ultra compact zoom lens system". It
has 9 elements with spherical surfaces only. The focal length is 82.5 to 195 mm at f/3.5 to 4.5. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d14 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 82.5 | 3.5 | not given | 3.5 | 41.483 | 18.614 | 38.363898 |
| 2 | 140 | not given | not given | 34.453 | 19.757 | 9.386 | 60.323477 |
| 3 | 195 | 4.5 | not given | 58.497 | 3.5 | 1.6 | 76.867726 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.891 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 50.677 | 1.049 | air |  |
| 3 | 54.549 | 6.5 | 1.6968 / 56.47 | element 2 |
| 4 | -3361.57 | d4 | air |  |
| 5 | -67.627 | 1.5 | 1.618 / 63.45 | element 3 |
| 6 | 80.318 | 0.714 | air |  |
| 7 | 109.461 | 2.5 | 1.80518 / 25.43 | element 4 |
| 8 | 23781.2 | d8 | air |  |
| 9 | 79.463 | 1.3 | 1.84666 / 23.88 | element 5 |
| 10 | 32.734 | 1.311 | air |  |
| 11 | 38.62 | 4 | 1.58913 / 61.11 | element 6 |
| 12 | -99.087 | 0.15 | air |  |
| 13 | 43.225 | 3.5 | 1.5168 / 64.12 | element 7 |
| 14 | -81.389 | d14 | air |  |
| 15 | -118.662 | 3.5 | 1.80518 / 25.43 | element 8 |
| 16 | -28.002 | 1.8 | 1.67003 / 47.15 | element 9 |
| 17 | 30.748 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.5 | mm | 0.33 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 140 | mm | 0.56 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
