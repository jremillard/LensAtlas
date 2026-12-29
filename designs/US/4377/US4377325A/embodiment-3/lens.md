# Zoom lens, 10 elements, 102.71 to 193.23 mm

- lens: US4377325A/embodiment-3
- source: US4377325A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102.71 to 193.23
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Bright and compact optical-compensation
type zoom lens system". It has 10 elements with spherical surfaces only. The focal length is 102.71
to 193.23 mm. The table gives 3 positions.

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
| 1 | 102.71 | not given | not given | 1.879 | 39.428 | 13.804 | 90.241437 |
| 2 | 147.8 | not given | not given | 22.954 | 18.354 | 34.878 | 90.006313 |
| 3 | 193.23 | not given | not given | 38.089 | 3.218 | 50.013 | 90.022919 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.719 | 7.8 | 1.60311 / 60.7 | element 1 |
| 2 | -178.01 | 2.49 | 1.59551 / 39.2 | element 2 |
| 3 | 213.01 | d3 | air |  |
| 4 | 127.605 | 1.58 | 1.47069 / 67.4 | element 3 |
| 5 | 50.027 | 5.63 | air |  |
| 6 | -52.717 | 1.49 | 1.56873 / 63.2 | element 4 |
| 7 | 76.081 | 6.3 | 1.68893 / 31.1 | element 5 |
| 8 | -516.424 | d8 | air |  |
| 9 | 95.301 | 1.51 | 1.80518 / 25.4 | element 6 |
| 10 | 44.296 | 8.23 | 1.62299 / 58.1 | element 7 |
| 11 | -86.766 | d11 | air |  |
| 12 | 45.454 | 4.71 | 1.72 / 46 | element 8 |
| 13 | 105.219 | 9.32 | air |  |
| 14 | -2263.939 | 3.22 | 1.66755 / 41.9 | element 9 |
| 15 | 43.134 | 9.05 | air |  |
| 16 | 95.423 | 4.43 | 1.62012 / 49.7 | element 10 |
| 17 | -2903.76 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.71 | mm | 0.411 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 147.8 | mm | 0.591 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 193.23 | mm | 0.773 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
