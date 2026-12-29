# Zoom lens, 10 elements, 102.57 to 193 mm

- lens: US4377325A/embodiment-1
- source: US4377325A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102.57 to 193
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Bright and compact optical-compensation
type zoom lens system". It has 10 elements with spherical surfaces only. The focal length is 102.57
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

| position | focal length | F-number | half field (deg) | d3 | d8 | d11 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 102.57 | not given | not given | 5.616 | 37.409 | 6.759 | 110.196248 |
| 2 | 147.62 | not given | not given | 26.691 | 16.335 | 27.833 | 109.94765 |
| 3 | 193 | not given | not given | 41.826 | 1.199 | 42.968 | 109.948388 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.068 | 8.16 | 1.63854 / 55.4 | element 1 |
| 2 | -89.917 | 2.56 | 1.6398 / 34.5 | element 2 |
| 3 | 430.595 | d3 | air |  |
| 4 | 630.592 | 1.58 | 1.47069 / 67.4 | element 3 |
| 5 | 53.66 | 5.28 | air |  |
| 6 | -51.723 | 1.49 | 1.56873 / 63.2 | element 4 |
| 7 | 57.981 | 6.4 | 1.64769 / 33.8 | element 5 |
| 8 | -167.369 | d8 | air |  |
| 9 | 97.414 | 1.51 | 1.80518 / 25.4 | element 6 |
| 10 | 42.127 | 7.99 | 1.64328 / 47.9 | element 7 |
| 11 | -90.745 | d11 | air |  |
| 12 | 53.361 | 3.89 | 1.617 / 62.8 | element 8 |
| 13 | 2063.483 | 5.93 | air |  |
| 14 | -72.391 | 2.09 | 1.56732 / 42.8 | element 9 |
| 15 | 59.667 | 7.4 | air |  |
| 16 | -75.87 | 5.74 | 1.6516 / 58.7 | element 10 |
| 17 | -43.246 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.57 | mm | 0.41 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 147.62 | mm | 0.59 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 193 | mm | 0.772 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
