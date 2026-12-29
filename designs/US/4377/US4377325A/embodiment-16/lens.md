# Zoom lens, 9 elements, 103.47 to 193 mm

- lens: US4377325A/embodiment-16
- source: US4377325A
- example: Embodiment 16, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103.47 to 193
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Bright and compact optical-compensation
type zoom lens system". It has 9 elements with spherical surfaces only. The focal length is 103.47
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
| 1 | 103.47 | not given | not given | 5.166 | 32.565 | 5.851 | 96.992824 |
| 2 | 150.12 | not given | not given | 23.766 | 13.965 | 24.451 | 96.969363 |
| 3 | 193 | not given | not given | 36.166 | 1.565 | 36.851 | 96.826579 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.369 | 5.18 | 1.641 / 56.9 | element 1 |
| 2 | -124.044 | 2.09 | 1.61293 / 37 | element 2 |
| 3 | 319.244 | d3 | air |  |
| 4 | -79.057 | 1.8 | 1.6825 / 44.7 | element 3 |
| 5 | 31.23 | 4 | 1.80518 / 25.4 | element 4 |
| 6 | 76.086 | d6 | air |  |
| 7 | 116.231 | 1.89 | 1.74077 / 27.8 | element 5 |
| 8 | 30.798 | 7.5 | 1.697 / 48.5 | element 6 |
| 9 | -82.003 | d9 | air |  |
| 10 | 65.384 | 6.4 | 1.6583 / 53.4 | element 7 |
| 11 | 560.402 | 9.47 | air |  |
| 12 | -58.027 | 3.65 | 1.57135 / 52.9 | element 8 |
| 13 | 82.065 | 4.5 | air |  |
| 14 | -76.837 | 4.5 | 1.6583 / 57.3 | element 9 |
| 15 | -41.224 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103.47 | mm | 0.414 | printed | lens table of Embodiment 16 in text.md |
| f_2 | focal length | position 2 | 150.12 | mm | 0.6 | printed | lens table of Embodiment 16 in text.md |
| f_3 | focal length | position 3 | 193 | mm | 0.772 | printed | lens table of Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
