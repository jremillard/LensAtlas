# Zoom lens, 9 elements, 103.21 to 193.98 mm

- lens: US4377325A/embodiment-15
- source: US4377325A
- example: Embodiment 15, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103.21 to 193.98
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Bright and compact optical-compensation
type zoom lens system". It has 9 elements with spherical surfaces only. The focal length is 103.21
to 193.98 mm. The table gives 3 positions.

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
| 1 | 103.21 | not given | not given | 5.861 | 38.303 | 7.685 | 105.032963 |
| 2 | 150.42 | not given | not given | 26.861 | 17.303 | 28.685 | 105.00761 |
| 3 | 193.98 | not given | not given | 40.861 | 3.303 | 42.685 | 104.819992 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.732 | 5.8 | 1.641 / 56.9 | element 1 |
| 2 | -162.479 | 2.3 | 1.61293 / 37 | element 2 |
| 3 | 361.524 | d3 | air |  |
| 4 | -83.421 | 2 | 1.62012 / 49.7 | element 3 |
| 5 | 32.836 | 4 | 1.76182 / 26.6 | element 4 |
| 6 | 71.388 | d6 | air |  |
| 7 | 121.646 | 2.1 | 1.69895 / 30.1 | element 5 |
| 8 | 33.117 | 7.3 | 1.6583 / 57.3 | element 6 |
| 9 | -88.167 | d9 | air |  |
| 10 | 53.895 | 4.4 | 1.6485 / 53 | element 7 |
| 11 | 365.658 | 6.5 | air |  |
| 12 | -65.215 | 2.5 | 1.57957 / 53.8 | element 8 |
| 13 | 71.468 | 3.5 | air |  |
| 14 | -77.557 | 3.5 | 1.6485 / 53 | element 9 |
| 15 | -41.329 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103.21 | mm | 0.413 | printed | lens table of Embodiment 15 in text.md |
| f_2 | focal length | position 2 | 150.42 | mm | 0.602 | printed | lens table of Embodiment 15 in text.md |
| f_3 | focal length | position 3 | 193.98 | mm | 0.776 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
