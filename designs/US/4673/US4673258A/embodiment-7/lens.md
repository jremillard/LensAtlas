# Zoom lens, 10 elements, 102 to 195 mm, f/5.7

- lens: US4673258A/embodiment-7
- source: US4673258A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102 to 195
- f_number: 5.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Ultra compact zoom lens system". It
has 10 elements with spherical surfaces only. The focal length is 102 to 195 mm at f/5.7. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 102 | 5.7 | not given | 2.5 | 23.818 | 27.705 | 36.397513 |
| 2 | 150 | 5.7 | not given | 28.451 | 10.887 | 14.685 | 49.420854 |
| 3 | 195 | 5.7 | not given | 48.024 | 4 | 2 | 62.105873 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.312 | 2 | 1.84666 / 23.88 | element 1 |
| 2 | 41.648 | 4 | 1.618 / 63.45 | element 2 |
| 3 | 358.341 | 0.15 | air |  |
| 4 | 53.394 | 2.5 | 1.5168 / 64.12 | element 3 |
| 5 | 71.383 | d5 | air |  |
| 6 | -65.392 | 1.5 | 1.6968 / 56.47 | element 4 |
| 7 | 58.163 | 0.432 | air |  |
| 8 | 55.616 | 2.5 | 1.75 / 25.14 | element 5 |
| 9 | 165.908 | d9 | air |  |
| 10 | 323.18 | 2 | 1.5168 / 64.12 | element 6 |
| 11 | -53.138 | 0.15 | air |  |
| 12 | 71.196 | 3 | 1.5168 / 64.12 | element 7 |
| 13 | -33.634 | 1.1 | 1.80518 / 25.43 | element 8 |
| 14 | -69.513 | d14 | air |  |
| 15 | -154.652 | 2.835 | 1.75 / 25.14 | element 9 |
| 16 | -32.059 | 0.883 | air |  |
| 17 | -28.858 | 1.8 | 1.7725 / 49.77 | element 10 |
| 18 | 47.672 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102 | mm | 0.408 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
