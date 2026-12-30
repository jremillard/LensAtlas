# Zoom projection lens, 13 elements, 1 mm

- lens: US6809877B2/embodiment-1
- source: US6809877B2
- example: Embodiment 1, in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.27
- f_number: not given
- half_field_deg: not given
- magnification: -0.0118
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens and projection
display device using the same". It has 13 elements with spherical surfaces only. The focal length is
1 to 1.27 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 83.249 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d13 | d15 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 0.538 | 0.453 | 0.711 | 0.037 | 0.000973 |
| 2 | 1.13 | not given | not given | 0.419 | 0.223 | 0.841 | 0.256 | 0.000580 |
| 3 | 1.27 | not given | not given | 0.31 | 0.169 | 0.726 | 0.535 | -0.000412 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.87 | 0.23 | 1.7725 / 49.6 | element 1 |
| 2 | -194.005 | 0.007 | air |  |
| 3 | 2.816 | 0.082 | 1.497 / 81.5 | element 2 |
| 4 | 0.831 | 0.449 | air |  |
| 5 | -1.96 | 0.063 | 1.80518 / 25.4 | element 3 |
| 6 | 2.113 | d6 | air |  |
| 7 | -8.948 | 0.181 | 1.834 / 37.2 | element 4 |
| 8 | -2.055 | 0.007 | air |  |
| 9 | 4.377 | 0.288 | 1.80518 / 25.4 | element 5 |
| 10 | -5.214 | d10 | air |  |
| 11 | -5.406 | 0.221 | 1.56384 / 60.7 | element 6 |
| 12 | -1.111 | 0.061 | 1.51742 / 52.4 | element 7 |
| 13 | -3.004 | d13 | air |  |
| 14 | 9.745 | 0.17 | 1.48749 / 70.2 | element 8 |
| 15 | -1.733 | d15 | air |  |
| 16 | 1.499 | 0.043 | 1.54814 / 45.8 | element 9 |
| 17 | 0.902 | 0.27 | air |  |
| 18 | -0.764 | 0.054 | 1.80518 / 25.4 | element 10 |
| 19 | 1.919 | 0.379 | 1.618 / 63.4 | element 11 |
| 20 | -1.175 | 0.009 | air |  |
| 21 | 4.782 | 0.377 | 1.618 / 63.4 | element 12 |
| 22 | -1.605 | 0.009 | air |  |
| 23 | 4.237 | 0.203 | 1.80518 / 25.4 | element 13 |
| 24 | -9.346 | 0.57 | air |  |
| 25 | infinity | 1.297 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 1.13 | mm | 0.008 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 1.27 | mm | 0.008 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths of positions 2 and 3 are the printed zoom ratios times the shortest focal
  length. All lengths of the patent are divided by about the shortest focal length.
- Object distance: calculated from the printed magnification at the short end, -0.0118. With it the
  image stays in its place at all three positions, at the end of the glass block.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.