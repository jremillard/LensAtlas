# Zoom lens, 9 elements, 102.43 to 193 mm

- lens: US4377325A/embodiment-12
- source: US4377325A
- example: Embodiment 12, in text.md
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
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d6 | d9 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 102.43 | not given | not given | 4.856 | 39.398 | 3.793 | 105.17141 |
| 2 | 147.68 | not given | not given | 25.178 | 19.076 | 24.115 | 105.068133 |
| 3 | 193 | not given | not given | 39.773 | 4.481 | 38.71 | 104.926676 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90 | 8.12 | 1.72 / 50.3 | element 1 |
| 2 | -188.77 | 2.54 | 1.72151 / 29.2 | element 2 |
| 3 | 211.414 | d3 | air |  |
| 4 | -88.728 | 2.01 | 1.72 / 46 | element 3 |
| 5 | 32.722 | 5.1 | 1.80518 / 25.4 | element 4 |
| 6 | 95.135 | d6 | air |  |
| 7 | 66.387 | 1.46 | 1.7847 / 26.2 | element 5 |
| 8 | 37.268 | 12.28 | 1.5112 / 60.5 | element 6 |
| 9 | -67.633 | d9 | air |  |
| 10 | 87.09 | 6.66 | 1.741 / 52.7 | element 7 |
| 11 | -126.453 | 6.36 | air |  |
| 12 | -40.681 | 2.58 | 1.57501 / 41.5 | element 8 |
| 13 | 95.699 | 5.36 | air |  |
| 14 | -34.928 | 4.49 | 1.757 / 47.9 | element 9 |
| 15 | -28.783 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.43 | mm | 0.41 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 147.68 | mm | 0.591 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 193 | mm | 0.772 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
