# Zoom projection lens, 13 elements, 1 mm

- lens: US6809877B2/embodiment-2
- source: US6809877B2
- example: Embodiment 2, in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.25
- f_number: not given
- half_field_deg: not given
- magnification: -0.0118
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens and projection
display device using the same". It has 13 elements with spherical surfaces only. The focal length is
1 to 1.25 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 83.203 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d13 | d15 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 0.651 | 0.457 | 0.824 | 0.037 | -0.001016 |
| 2 | 1.2 | not given | not given | 0.457 | 0.308 | 0.646 | 0.557 | -0.000344 |
| 3 | 1.25 | not given | not given | 0.417 | 0.339 | 0.51 | 0.702 | -0.000932 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.801 | 0.212 | 1.7725 / 49.6 | element 1 |
| 2 | 29.625 | 0.007 | air |  |
| 3 | 1.967 | 0.082 | 1.713 / 53.9 | element 2 |
| 4 | 0.883 | 0.448 | air |  |
| 5 | -2.1 | 0.063 | 1.80518 / 25.4 | element 3 |
| 6 | 2.287 | d6 | air |  |
| 7 | -6.162 | 0.181 | 1.804 / 46.6 | element 4 |
| 8 | -1.962 | 0.007 | air |  |
| 9 | 2.991 | 0.206 | 1.80518 / 25.4 | element 5 |
| 10 | -8.407 | d10 | air |  |
| 11 | -4.169 | 0.246 | 1.51633 / 64.1 | element 6 |
| 12 | -0.848 | 0.061 | 1.51742 / 52.4 | element 7 |
| 13 | -2.263 | d13 | air |  |
| 14 | 20.331 | 0.145 | 1.48749 / 70.2 | element 8 |
| 15 | -2.318 | d15 | air |  |
| 16 | 2.285 | 0.043 | 1.58144 / 40.8 | element 9 |
| 17 | 1.137 | 0.256 | air |  |
| 18 | -0.812 | 0.054 | 1.80518 / 25.4 | element 10 |
| 19 | 2.354 | 0.351 | 1.618 / 63.4 | element 11 |
| 20 | -1.231 | 0.009 | air |  |
| 21 | 8.077 | 0.326 | 1.60311 / 60.6 | element 12 |
| 22 | -1.645 | 0.009 | air |  |
| 23 | 2.907 | 0.238 | 1.834 / 37.2 | element 13 |
| 24 | -10.227 | 0.57 | air |  |
| 25 | infinity | 1.298 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 1.2 | mm | 0.008 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 1.25 | mm | 0.008 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths of positions 2 and 3 are the printed zoom ratios times the shortest focal
  length. All lengths of the patent are divided by about the shortest focal length.
- Object distance: calculated from the printed magnification at the short end, -0.0118. With it the
  image stays in its place at all three positions, at the end of the glass block.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.