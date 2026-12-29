# Zoom lens, 9 elements, 102.43 to 193 mm

- lens: US4377325A/embodiment-13
- source: US4377325A
- example: Embodiment 13, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102.43 to 193
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Bright and compact optical-compensation
type zoom lens system". It has 9 elements with spherical surfaces only. The focal length is 102.43
to 193 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d6 | d9 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 102.43 | not given | not given | 7.055 | 40.819 | 4.362 | 105.250279 |
| 2 | 147.68 | not given | not given | 27.377 | 20.497 | 24.684 | 105.160979 |
| 3 | 193 | not given | not given | 41.972 | 5.902 | 39.279 | 105.030741 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.804 | 8.12 | 1.6935 / 53.2 | element 1 |
| 2 | -112.521 | 2.54 | 1.6727 / 32.1 | element 2 |
| 3 | 424.128 | d3 | air |  |
| 4 | -87.131 | 2.01 | 1.72 / 43.7 | element 3 |
| 5 | 29.983 | 5.73 | 1.7847 / 26.2 | element 4 |
| 6 | 99.986 | d6 | air |  |
| 7 | 64.722 | 1.46 | 1.72151 / 29.2 | element 5 |
| 8 | 34.909 | 9 | 1.51112 / 60.5 | element 6 |
| 9 | -74.582 | d9 | air |  |
| 10 | 68.175 | 4.22 | 1.72916 / 54.7 | element 7 |
| 11 | -179.302 | 7.03 | air |  |
| 12 | -44.073 | 1.74 | 1.57309 / 42.6 | element 8 |
| 13 | 65.55 | 5.98 | air |  |
| 14 | -38.983 | 4.94 | 1.6935 / 53.2 | element 9 |
| 15 | -29.562 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.43 | mm | 0.41 | printed | lens table of Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 147.68 | mm | 0.591 | printed | lens table of Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 193 | mm | 0.772 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
