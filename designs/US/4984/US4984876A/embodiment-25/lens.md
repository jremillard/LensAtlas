# Zoom lens, 8 elements, 24.7 to 10.2 mm, f/1.61

- lens: US4984876A/embodiment-25
- source: US4984876A
- example: Embodiment 25, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 10.2
- f_number: 1.61
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
with spherical surfaces only. The focal length is 24.7 to 10.2 mm at f/1.61. The table gives 3
positions.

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
| 1 | 24.7 | 1.61 | not given | 14.241 | 2.8 | 1.8 | 2 | 0.111587 |
| 2 | not given | not given | not given | 6.096 | 10.945 | 1.179 | 2.621 | 0.111881 |
| 3 | 10.2 | 1.61 | not given | 1 | 16.041 | 1.6 | 2.2 | 0.11235 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.712 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 17.301 | 1.3 | air |  |
| 3 | 18.791 | 3.95 | 1.713 / 53.9 | element 2 |
| 4 | -236.859 | d4 | air |  |
| 5 | -59.993 | 1 | 1.713 / 53.9 | element 3 |
| 6 | 9.509 | 1.7 | air |  |
| 7 | 9.73 | 2.4 | 1.84666 / 23.8 | element 4 |
| 8 | 11.661 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -383.646 | 2.2 | 1.7725 / 49.8 | element 5 |
| 11 | -18.476 | 0.1 | air |  |
| 12 | 8.892 | 3 | 1.7725 / 49.8 | element 6 |
| 13 | -188.536 | 0.5 | air |  |
| 14 | -37.863 | 4.1 | 1.80518 / 25.4 | element 7 |
| 15 | 6.559 | 1.2 | air |  |
| 16 | 20.685 | 2.8 | 1.78831 / 47.3 | element 8 |
| 17 | -23.562 | d17 | air |  |
| 18 | infinity | 8.6 | 1.5168 / 64.1 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Embodiment 25 in text.md |
| f_3 | focal length | position 3 | 10.2 | mm | 0.051 | printed | lens table of Embodiment 25 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
