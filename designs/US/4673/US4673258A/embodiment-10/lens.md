# Zoom lens, 10 elements, 76.5 to 147 mm, f/4.6

- lens: US4673258A/embodiment-10
- source: US4673258A
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 76.5 to 147
- f_number: 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Ultra compact zoom lens system". It
has 10 elements with spherical surfaces only. The focal length is 76.5 to 147 mm at f/4.6. The table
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

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 76.5 | 4.6 | not given | 4.3 | 19.095 | 22.207 | 36.65827 |
| 2 | 100 | 4.6 | not given | 18.653 | 12.748 | 14.202 | 51.010186 |
| 3 | 147 | 4.6 | not given | 41.603 | 2.5 | 1.5 | 73.958002 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.637 | 1.8 | 1.80518 / 25.43 | element 1 |
| 2 | 40.681 | 1 | air |  |
| 3 | 41.478 | 4.5 | 1.708 / 53.23 | element 2 |
| 4 | 795.633 | d4 | air |  |
| 5 | -33.537 | 1.4 | 1.744 / 44.93 | element 3 |
| 6 | 62.111 | 1.6 | air |  |
| 7 | -87.76 | 1.433 | 1.5231 / 50.95 | element 4 |
| 8 | 106.641 | 0.25 | air |  |
| 9 | 67.531 | 3.5 | 1.8075 / 35.45 | element 5 |
| 10 | -43.111 | d10 | air |  |
| 11 | -159.355 | 2.5 | 1.51728 / 69.43 | element 6 |
| 12 | -44.769 | 0.12 | air |  |
| 13 | 71.133 | 4.8 | 1.51728 / 69.43 | element 7 |
| 14 | -29.534 | 0.6 | air |  |
| 15 | -28.334 | 1.5 | 1.84666 / 23.88 | element 8 |
| 16 | -47.815 | d16 | air |  |
| 17 | -190.503 | 3.3 | 1.67339 / 29.25 | element 9 |
| 18 | -45.43 | 1.8 | 1.67 / 57.07 | element 10 |
| 19 | 51.455 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.5 | mm | 0.306 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 147 | mm | 0.588 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
