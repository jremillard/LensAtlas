# Zoom lens, 8 elements, 103.45 to 193 mm

- lens: US4377325A/embodiment-18
- source: US4377325A
- example: Embodiment 18, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103.45 to 193
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Bright and compact optical-compensation
type zoom lens system". It has 8 elements with spherical surfaces only. The focal length is 103.45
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

| position | focal length | F-number | half field (deg) | d3 | d6 | d9 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 103.45 | not given | not given | 5.595 | 42.225 | 12.463 | 116.957679 |
| 2 | 149.94 | not given | not given | 26.582 | 21.238 | 33.45 | 117.013412 |
| 3 | 193 | not given | not given | 40.615 | 7.205 | 47.483 | 116.972565 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.075 | 6.2 | 1.641 / 56.9 | element 1 |
| 2 | -170.085 | 2.3 | 1.61293 / 37 | element 2 |
| 3 | 190.102 | d3 | air |  |
| 4 | -75.21 | 2 | 1.57135 / 52.9 | element 3 |
| 5 | 35.178 | 4 | 1.78472 / 25.7 | element 4 |
| 6 | 64.055 | d6 | air |  |
| 7 | 148.889 | 2.2 | 1.7285 / 28.5 | element 5 |
| 8 | 34.759 | 7.5 | 1.697 / 48.5 | element 6 |
| 9 | -90.578 | d9 | air |  |
| 10 | 108.982 | 3 | 1.691 / 54.8 | element 7 |
| 11 | 417.251 | 1.97 | air |  |
| 12 | -135.649 | 4.2 | 1.53172 / 48.9 | element 8 |
| 13 | -368.112 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103.45 | mm | 0.414 | printed | lens table of Embodiment 18 in text.md |
| f_2 | focal length | position 2 | 149.94 | mm | 0.6 | printed | lens table of Embodiment 18 in text.md |
| f_3 | focal length | position 3 | 193 | mm | 0.772 | printed | lens table of Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
