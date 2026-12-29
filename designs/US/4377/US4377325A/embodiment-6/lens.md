# Zoom lens, 10 elements, 102.69 to 193.4 mm

- lens: US4377325A/embodiment-6
- source: US4377325A
- example: Embodiment 6, in text.md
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
| 1 | 102.69 | not given | not given | 1.255 | 48.139 | 24.332 | 97.479512 |
| 2 | 144.97 | not given | not given | 26.486 | 22.908 | 49.563 | 97.263798 |
| 3 | 193.4 | not given | not given | 47.188 | 2.206 | 70.265 | 96.979389 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.279 | 3 | 1.64769 / 33.8 | element 1 |
| 2 | 65.37 | 6 | 1.6516 / 58.7 | element 2 |
| 3 | 310.971 | d3 | air |  |
| 4 | -303.957 | 2 | 1.51633 / 64.2 | element 3 |
| 5 | 95.796 | 4 | air |  |
| 6 | -72.999 | 2 | 1.691 / 54.8 | element 4 |
| 7 | 120.852 | 4.81 | 1.68893 / 31.1 | element 5 |
| 8 | -123.895 | d8 | air |  |
| 9 | 173.609 | 1.92 | 1.78472 / 25.7 | element 6 |
| 10 | 59.603 | 8 | 1.691 / 54.8 | element 7 |
| 11 | -113.364 | d11 | air |  |
| 12 | 32.184 | 5.05 | 1.63854 / 55.4 | element 8 |
| 13 | 62.499 | 5.72 | air |  |
| 14 | -2741.179 | 3.4 | 1.56732 / 42.8 | element 9 |
| 15 | 32.061 | 5.89 | air |  |
| 16 | 87.089 | 5.45 | 1.61484 / 51.2 | element 10 |
| 17 | -270.876 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.69 | mm | 0.411 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 144.97 | mm | 0.58 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 193.4 | mm | 0.774 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
