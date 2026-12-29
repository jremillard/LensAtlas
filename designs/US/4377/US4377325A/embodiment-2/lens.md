# Zoom lens, 10 elements, 102.58 to 193 mm

- lens: US4377325A/embodiment-2
- source: US4377325A
- example: Embodiment 2, in text.md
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
| 1 | 102.58 | not given | not given | 4.714 | 37.563 | 3.119 | 105.21697 |
| 2 | 147.62 | not given | not given | 25.789 | 16.489 | 24.193 | 104.980466 |
| 3 | 193 | not given | not given | 40.924 | 1.353 | 39.328 | 104.994903 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.22 | 8.27 | 1.6935 / 53.2 | element 1 |
| 2 | -116.871 | 2.56 | 1.6727 / 32.1 | element 2 |
| 3 | 294.901 | d3 | air |  |
| 4 | 459.551 | 1.58 | 1.47069 / 67.4 | element 3 |
| 5 | 55.4 | 5.29 | air |  |
| 6 | -49.782 | 1.49 | 1.56873 / 63.2 | element 4 |
| 7 | 68.045 | 6.33 | 1.6398 / 34.5 | element 5 |
| 8 | -157.932 | d8 | air |  |
| 9 | 100.383 | 1.51 | 1.80518 / 25.4 | element 6 |
| 10 | 45.145 | 8.13 | 1.64328 / 47.9 | element 7 |
| 11 | -90.856 | d11 | air |  |
| 12 | 51.818 | 4.54 | 1.6935 / 53.2 | element 8 |
| 13 | 127.254 | 7.1 | air |  |
| 14 | -283.406 | 2.78 | 1.59551 / 39.2 | element 9 |
| 15 | 53.47 | 8.59 | air |  |
| 16 | 361.809 | 6.61 | 1.6935 / 53.2 | element 10 |
| 17 | -161.703 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.58 | mm | 0.41 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 147.62 | mm | 0.59 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 193 | mm | 0.772 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
