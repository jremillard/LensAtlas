# Zoom lens, 8 elements, 17.8 to 9.2 mm, f/1.61 to 1.74

- lens: US4984876A/embodiment-19
- source: US4984876A
- example: Embodiment 19, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.8 to 9.2
- f_number: 1.61 to 1.74
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
with spherical surfaces only. The focal length is 17.8 to 9.2 mm at f/1.61 to 1.74. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 17.8 | 1.61 | not given | 9.466 | 2.6 | 1.5 | 2 | 2.119328 |
| 2 | not given | not given | not given | 4.498 | 7.569 | 1.721 | 1.779 | 2.119111 |
| 3 | 9.2 | 1.74 | not given | 1 | 11.067 | 2.11 | 1.39 | 2.118896 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.81 | 1.2 | 1.80518 / 25.4 | element 1 |
| 2 | 16.129 | 1.3 | air |  |
| 3 | 22.297 | 3.8 | 1.713 / 53.9 | element 2 |
| 4 | -65.151 | d4 | air |  |
| 5 | -57.191 | 1 | 1.713 / 53.9 | element 3 |
| 6 | 8.421 | 1.8 | air |  |
| 7 | 8.465 | 2.2 | 1.84666 / 23.8 | element 4 |
| 8 | 9.83 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 9.231 | 3.6 | 1.7725 / 49.8 | element 5 |
| 11 | -26.549 | 1.9 | air |  |
| 12 | -9.52 | 2.8 | 1.80518 / 25.4 | element 6 |
| 13 | 11.086 | 0.9 | air |  |
| 14 | 158.556 | 2.7 | 1.7725 / 49.8 | element 7 |
| 15 | -12.13 | 0.1 | air |  |
| 16 | 12.569 | 3.4 | 1.7725 / 49.8 | element 8 |
| 17 | -567.082 | d17 | air |  |
| 18 | infinity | 8.6 | 1.5168 / 64.1 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.8 | mm | 0.0712 | printed | lens table of Embodiment 19 in text.md |
| f_3 | focal length | position 3 | 9.2 | mm | 0.051 | printed | lens table of Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
