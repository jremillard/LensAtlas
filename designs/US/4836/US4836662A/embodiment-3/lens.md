# Zoom lens, 11 elements, 72.45 to 193 mm, f/3.5 to 4.5

- lens: US4836662A/embodiment-3
- source: US4836662A
- example: Embodiment 3, in text.md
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
| 1 | 72.45 | 3.5 | not given | 1.514 | 27.451 | 48.283973 |
| 2 | 118.14 | not given | not given | 20.771 | 14.4 | 61.335412 |
| 3 | 193 | 4.5 | not given | 37.865 | 1.2 | 74.53665 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.567 | 2.3 | 1.80518 / 25.43 | element 1 |
| 2 | 44.857 | 10 | 1.58267 / 46.33 | element 2 |
| 3 | -285.287 | d3 | air |  |
| 4 | 337.164 | 5.01 | 1.80518 / 25.43 | element 3 |
| 5 | -36.739 | 1.45 | 1.66755 / 41.93 | element 4 |
| 6 | 48.075 | 5.1 | air |  |
| 7 | -35.811 | 1.03 | 1.6968 / 55.52 | element 5 |
| 8 | -414.819 | d8 | air |  |
| 9 | 135.589 | 7.05 | 1.67003 / 47.25 | element 6 |
| 10 | -26.431 | 1.01 | 1.80518 / 25.43 | element 7 |
| 11 | -91.828 | 0.28 | air |  |
| 12 | 34.838 | 6.34 | 1.61375 / 56.36 | element 8 |
| 13 | 131.591 | 30.37 | air |  |
| 14 | 291.464 | 2.77 | 1.834 / 37.16 | element 9 |
| 15 | -97.825 | 6.31 | air |  |
| 16 | -24.343 | 1.06 | 1.7725 / 49.66 | element 10 |
| 17 | -75.409 | 0.1 | air |  |
| 18 | 168.973 | 3.89 | 1.66755 / 41.93 | element 11 |
| 19 | -247.956 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.45 | mm | 0.29 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 118.14 | mm | 0.473 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 193 | mm | 0.772 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is fixed in the third lens group, which begins with surface 9.
