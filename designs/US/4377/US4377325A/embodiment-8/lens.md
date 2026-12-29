# Zoom lens, 10 elements, 102.58 to 193 mm

- lens: US4377325A/embodiment-8
- source: US4377325A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102.58 to 193
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Bright and compact optical-compensation
type zoom lens system". It has 10 elements with spherical surfaces only. The focal length is 102.58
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

| position | focal length | F-number | half field (deg) | d3 | d8 | d11 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 102.58 | not given | not given | 5.936 | 36.92 | 14.577 | 95.217742 |
| 2 | 147.62 | not given | not given | 27.011 | 15.846 | 35.651 | 94.982351 |
| 3 | 193 | not given | not given | 42.146 | 0.71 | 50.786 | 94.997657 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.643 | 6.74 | 1.6516 / 58.7 | element 1 |
| 2 | -212.523 | 2.49 | 1.64769 / 33.8 | element 2 |
| 3 | 191.847 | d3 | air |  |
| 4 | -315.514 | 1.58 | 1.51633 / 64.2 | element 3 |
| 5 | 73.972 | 5.23 | air |  |
| 6 | -50.788 | 1.58 | 1.691 / 54.8 | element 4 |
| 7 | 129.457 | 4.88 | 1.68893 / 31.1 | element 5 |
| 8 | -84.647 | d8 | air |  |
| 9 | 154.659 | 1.51 | 1.78472 / 25.7 | element 6 |
| 10 | 45.712 | 7.36 | 1.717 / 47.9 | element 7 |
| 11 | -90.848 | d11 | air |  |
| 12 | 54.9 | 5.19 | 1.6935 / 53.2 | element 8 |
| 13 | 136.19 | 8.55 | air |  |
| 14 | -180.558 | 3.11 | 1.60717 / 40.3 | element 9 |
| 15 | 62.987 | 8.8 | air |  |
| 16 | 206.328 | 5.15 | 1.697 / 48.5 | element 10 |
| 17 | -227.955 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.58 | mm | 0.41 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 147.62 | mm | 0.59 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 193 | mm | 0.772 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
