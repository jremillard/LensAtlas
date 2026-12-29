# Zoom lens, 10 elements, 102.58 to 193 mm

- lens: US4377325A/embodiment-4
- source: US4377325A
- example: Embodiment 4, in text.md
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
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d11 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 102.58 | not given | not given | 6.698 | 36.823 | 14.306 | 95.217679 |
| 2 | 147.62 | not given | not given | 27.773 | 15.749 | 35.38 | 94.98312 |
| 3 | 193 | not given | not given | 42.908 | 0.613 | 50.515 | 94.999328 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.93 | 2.49 | 1.64769 / 33.8 | element 1 |
| 2 | 47.682 | 6.74 | 1.6516 / 58.7 | element 2 |
| 3 | 231.179 | d3 | air |  |
| 4 | -266 | 1.58 | 1.51633 / 64.2 | element 3 |
| 5 | 74.861 | 5.23 | air |  |
| 6 | -51.543 | 1.58 | 1.691 / 54.8 | element 4 |
| 7 | 129.457 | 4.88 | 1.68893 / 31.1 | element 5 |
| 8 | -84.447 | d8 | air |  |
| 9 | 157.408 | 1.51 | 1.7847 / 26.2 | element 6 |
| 10 | 48.608 | 7.36 | 1.72 / 50.3 | element 7 |
| 11 | -91.938 | d11 | air |  |
| 12 | 57.692 | 5.19 | 1.6968 / 55.5 | element 8 |
| 13 | 171.955 | 8.55 | air |  |
| 14 | -131.619 | 3.11 | 1.57501 / 41.5 | element 9 |
| 15 | 68.064 | 8.8 | air |  |
| 16 | 1663.829 | 5.19 | 1.67 / 51.6 | element 10 |
| 17 | -124.903 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.58 | mm | 0.41 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 147.62 | mm | 0.59 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 193 | mm | 0.772 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
