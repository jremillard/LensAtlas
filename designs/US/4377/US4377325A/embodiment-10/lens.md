# Zoom lens, 10 elements, 102.57 to 193 mm

- lens: US4377325A/embodiment-10
- source: US4377325A
- example: Embodiment 10, in text.md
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
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d11 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 102.57 | not given | not given | 5.641 | 37.314 | 6.823 | 110.238524 |
| 2 | 147.62 | not given | not given | 26.716 | 16.24 | 27.897 | 110.005597 |
| 3 | 193 | not given | not given | 41.851 | 1.104 | 43.032 | 110.023461 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.943 | 8.16 | 1.641 / 56.9 | element 1 |
| 2 | -88.174 | 2.56 | 1.6398 / 34.5 | element 2 |
| 3 | 413.942 | d3 | air |  |
| 4 | 592.383 | 1.58 | 1.47069 / 67.4 | element 3 |
| 5 | 52.878 | 5.28 | air |  |
| 6 | -50.695 | 1.49 | 1.56384 / 60.7 | element 4 |
| 7 | 58.485 | 6.39 | 1.64769 / 33.8 | element 5 |
| 8 | -162.423 | d8 | air |  |
| 9 | 98.044 | 1.51 | 1.78472 / 25.7 | element 6 |
| 10 | 41.174 | 8.01 | 1.6393 / 44.9 | element 7 |
| 11 | -90.784 | d11 | air |  |
| 12 | 52.793 | 3.95 | 1.617 / 62.8 | element 8 |
| 13 | 495.894 | 6.01 | air |  |
| 14 | -79.838 | 2.16 | 1.5814 / 40.8 | element 9 |
| 15 | 61.776 | 7.38 | air |  |
| 16 | -93.198 | 5.59 | 1.6516 / 58.7 | element 10 |
| 17 | -47.068 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.57 | mm | 0.41 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 147.62 | mm | 0.59 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 193 | mm | 0.772 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
