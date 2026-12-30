# Zoom lens, 11 elements, 30.943 to 101.998 mm, f/2.98 to 7.63

- lens: US5042926A/embodiment-2
- source: US5042926A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 30.943 to 101.998
- f_number: 2.98 to 7.63
- half_field_deg: 37.2 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens and focusing method". It has 11
elements with spherical surfaces only. The focal length is 30.943 to 101.998 mm at f/2.98 to 7.63,
with a half field of 37.2 to 11.9 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d20 |
|---|---|---|---|---|---|---|
| 1 | 30.943 | 2.98 | 37.2 | 20.079 | 12.344 | 2.570705 |
| 2 | 36.001 | not given | not given | 13.51 | 12.719 | 4.156674 |
| 3 | 60.596 | not given | not given | 7.089 | 5.044 | 26.77421 |
| 4 | 101.998 | 7.63 | 11.9 | 0.51 | 1.349 | 57.835717 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -62.707 | 1.6 | 1.6968 / 55.5 | element 1 |
| 2 | 23.134 | 1.2 | air |  |
| 3 | 24.394 | 3.4 | 1.64769 / 33.8 | element 2 |
| 4 | 183.184 | d4 | air |  |
| 5 | 24.14 | 3 | 1.713 / 53.9 | element 3 |
| 6 | -50 | 1.2 | 1.84666 / 23.8 | element 4 |
| 7 | -132.466 | 1.7 | air |  |
| 8 | 17.138 | 2.2 | 1.58913 / 61.3 | element 5 |
| 9 | 66.643 | 0.9 | air |  |
| 10 | -62.259 | 4.5 | 1.834 / 37.3 | element 6 |
| 11 | 15.206 | 1.1 | air |  |
| 12 | 25.6 | 3 | 1.58913 / 61.3 | element 7 |
| 13 | -25.67 | d13 | air |  |
| 14 | -55.581 | 4 | 1.62004 / 36.3 | element 8 |
| 15 | -17.752 | 1.5 | air |  |
| 16 | -18.748 | 1.6 | 1.713 / 53.9 | element 9 |
| 17 | -87.503 | 4.6 | air |  |
| 18 | -15.624 | 1.4 | 1.7725 / 49.6 | element 10 |
| 19 | -62.392 | 3 | 1.72825 / 28.3 | element 11 |
| 20 | -30.602 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.943 | mm | 0.124 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 36.001 | mm | 0.144 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 60.596 | mm | 0.242 | printed | lens table of Embodiment 2 in text.md |
| f_4 | focal length | position 4 | 101.998 | mm | 0.408 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
