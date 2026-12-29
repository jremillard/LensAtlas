# Zoom lens, 9 elements, 102.43 to 193 mm

- lens: US4377325A/embodiment-11
- source: US4377325A
- example: Embodiment 11, in text.md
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
| 1 | 102.43 | not given | not given | 5.723 | 40.817 | 5.099 | 105.223121 |
| 2 | 147.68 | not given | not given | 26.045 | 20.495 | 25.421 | 105.132296 |
| 3 | 193 | not given | not given | 40.64 | 5.9 | 40.016 | 105.000434 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.385 | 8.12 | 1.6935 / 53.2 | element 1 |
| 2 | -147.812 | 2.54 | 1.68893 / 31.1 | element 2 |
| 3 | 265.59 | d3 | air |  |
| 4 | -89.008 | 2.01 | 1.72 / 46 | element 3 |
| 5 | 32.669 | 5.13 | 1.80518 / 25.4 | element 4 |
| 6 | 94.807 | d6 | air |  |
| 7 | 65.425 | 1.46 | 1.78472 / 25.7 | element 5 |
| 8 | 37.457 | 9.35 | 1.51112 / 60.5 | element 6 |
| 9 | -70.214 | d9 | air |  |
| 10 | 65.873 | 4.69 | 1.6935 / 53.2 | element 7 |
| 11 | -155.394 | 6.72 | air |  |
| 12 | -43.123 | 1.57 | 1.56444 / 43.8 | element 8 |
| 13 | 68.728 | 5.44 | air |  |
| 14 | -36.524 | 5.19 | 1.72 / 50.3 | element 9 |
| 15 | -29.335 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.43 | mm | 0.41 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 147.68 | mm | 0.591 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 193 | mm | 0.772 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
