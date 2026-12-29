# Zoom lens, 11 elements, 72.45 to 193 mm, f/3.5 to 4.5

- lens: US4836662A/embodiment-4
- source: US4836662A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.45 to 193
- f_number: 3.5 to 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Telephoto zoom lens system". It has 11
elements with spherical surfaces only. The focal length is 72.45 to 193 mm at f/3.5 to 4.5. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d19 |
|---|---|---|---|---|---|---|
| 1 | 72.45 | 3.5 | not given | 1.514 | 24.038 | 49.032595 |
| 2 | 118.14 | not given | not given | 23.824 | 13.117 | 59.951532 |
| 3 | 193 | 4.5 | not given | 41.312 | 1.2 | 71.860736 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.814 | 2.3 | 1.7552 / 27.51 | element 1 |
| 2 | 44.87 | 9 | 1.62012 / 49.66 | element 2 |
| 3 | -315.702 | d3 | air |  |
| 4 | -361.172 | 5.02 | 1.7552 / 27.51 | element 3 |
| 5 | -34.939 | 1.5 | 1.6516 / 58.52 | element 4 |
| 6 | 57.174 | 5.1 | air |  |
| 7 | -38.884 | 1.3 | 1.6968 / 55.52 | element 5 |
| 8 | -367.847 | d8 | air |  |
| 9 | 687.627 | 7.05 | 1.67003 / 47.25 | element 6 |
| 10 | -25.677 | 1.5 | 1.7847 / 26.22 | element 7 |
| 11 | -96.353 | 0.68 | air |  |
| 12 | 54.591 | 4 | 1.51633 / 64.15 | element 8 |
| 13 | 519.787 | 0.39 | air |  |
| 14 | 44.054 | 4 | 1.51742 / 52.41 | element 9 |
| 15 | 175.567 | 34.17 | air |  |
| 16 | 70.338 | 3 | 1.8061 / 40.95 | element 10 |
| 17 | -370.425 | 6.67 | air |  |
| 18 | -29.087 | 1.2 | 1.7725 / 49.66 | element 11 |
| 19 | -105.273 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.45 | mm | 0.29 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 118.14 | mm | 0.473 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 193 | mm | 0.772 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is fixed in the third lens group, which begins with surface 9.
