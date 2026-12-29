# Zoom lens, 10 elements, 102.55 to 193 mm

- lens: US4377325A/embodiment-9
- source: US4377325A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102.55 to 193
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Bright and compact optical-compensation
type zoom lens system". It has 10 elements with spherical surfaces only. The focal length is 102.55
to 193 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d11 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 102.55 | not given | not given | 6.315 | 37.574 | 24.17 | 112.224021 |
| 2 | 147.63 | not given | not given | 27.39 | 16.5 | 45.426 | 111.894391 |
| 3 | 193 | not given | not given | 42.525 | 1.364 | 60.381 | 112.003819 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.546 | 8 | 1.60311 / 60.7 | element 1 |
| 2 | -109.204 | 2.49 | 1.5927 / 35.3 | element 2 |
| 3 | 589.506 | d3 | air |  |
| 4 | 531.834 | 1.58 | 1.47069 / 67.4 | element 3 |
| 5 | 55.243 | 5.23 | air |  |
| 6 | -50.403 | 1.49 | 1.56873 / 63.2 | element 4 |
| 7 | 48.592 | 6.3 | 1.61293 / 37 | element 5 |
| 8 | -146.241 | d8 | air |  |
| 9 | 95.275 | 1.51 | 1.80518 / 25.4 | element 6 |
| 10 | 42.377 | 8 | 1.64328 / 47.9 | element 7 |
| 11 | -93.466 | d11 | air |  |
| 12 | 57.906 | 3.53 | 1.72916 / 54.7 | element 8 |
| 13 | 81.621 | 5.73 | air |  |
| 14 | -46.913 | 2.04 | 1.59551 / 39.2 | element 9 |
| 15 | 110.375 | 5.9 | air |  |
| 16 | 1179.425 | 4.5 | 1.72916 / 54.7 | element 10 |
| 17 | -49.279 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.55 | mm | 0.41 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 147.63 | mm | 0.591 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 193 | mm | 0.772 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
