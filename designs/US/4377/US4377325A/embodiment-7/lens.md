# Zoom lens, 10 elements, 102.69 to 193.4 mm

- lens: US4377325A/embodiment-7
- source: US4377325A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102.69 to 193.4
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Bright and compact optical-compensation
type zoom lens system". It has 10 elements with spherical surfaces only. The focal length is 102.69
to 193.4 mm. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d8 | d11 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 102.69 | not given | not given | 3.249 | 47.493 | 24.121 | 97.47415 |
| 2 | 144.97 | not given | not given | 28.48 | 22.262 | 49.352 | 97.258112 |
| 3 | 193.4 | not given | not given | 49.182 | 1.56 | 70.054 | 96.973421 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.817 | 3 | 1.64769 / 33.8 | element 1 |
| 2 | 65.29 | 6 | 1.6516 / 58.7 | element 2 |
| 3 | 557.645 | d3 | air |  |
| 4 | -229.584 | 2 | 1.56873 / 63.2 | element 3 |
| 5 | 110.963 | 4 | air |  |
| 6 | -73.683 | 2 | 1.755 / 52.3 | element 4 |
| 7 | 434.45 | 5 | 1.7552 / 27.5 | element 5 |
| 8 | -112.23 | d8 | air |  |
| 9 | 176.246 | 1.92 | 1.78472 / 25.7 | element 6 |
| 10 | 65.907 | 8 | 1.6935 / 53.2 | element 7 |
| 11 | -116.042 | d11 | air |  |
| 12 | 36.32 | 5.05 | 1.63854 / 55.4 | element 8 |
| 13 | 108.169 | 5.72 | air |  |
| 14 | -243.74 | 3.4 | 1.56732 / 42.8 | element 9 |
| 15 | 36.744 | 5.89 | air |  |
| 16 | 1812.39 | 5.45 | 1.62299 / 58.1 | element 10 |
| 17 | -90.179 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.69 | mm | 0.411 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 144.97 | mm | 0.58 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 193.4 | mm | 0.774 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
