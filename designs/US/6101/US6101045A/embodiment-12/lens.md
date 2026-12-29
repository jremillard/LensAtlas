# Zoom lens, 16 elements, 103 to 388 mm, f/4.6

- lens: US6101045A/embodiment-12
- source: US6101045A
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 388
- f_number: 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 16 elements with
spherical surfaces only. The focal length is 103 to 388 mm at f/4.6. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d10 | d14 | d20 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 103 | 4.6 | not given | 7.107 | 59.218 | 5.596 | 25.493 | 49.852702 |
| 2 | 200 | 4.6 | not given | 50.107 | 29.111 | 35.703 | 17.297 | 58.055184 |
| 3 | 388 | 4.6 | not given | 79.402 | 11.93 | 52.884 | 0.8 | 74.566631 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 167.916 | 2.746 | 1.80518 / 25.43 | element 1 |
| 2 | 107.289 | 0.01 | 1.514 / 42.83 | element 2 |
| 3 | 107.289 | 7.24 | 1.48749 / 70.15 | element 3 |
| 4 | -354.482 | 0.2 | air |  |
| 5 | 112.116 | 4.983 | 1.48749 / 70.15 | element 4 |
| 6 | 438.989 | d6 | air |  |
| 7 | -126.463 | 1.423 | 1.805 / 40.97 | element 5 |
| 8 | 35.938 | 2.415 | air |  |
| 9 | 39.795 | 3.592 | 1.78472 / 25.7 | element 6 |
| 10 | 315 | d10 | air |  |
| 11 | -199.356 | 1.593 | 1.84666 / 23.89 | element 7 |
| 12 | 156.117 | 2.574 | air |  |
| 13 | 165.707 | 5.289 | 1.60729 / 49.34 | element 8 |
| 14 | -58.284 | d14 | air |  |
| 15 | 68.284 | 6.45 | 1.51728 / 69.43 | element 9 |
| 16 | -46.789 | 0.01 | 1.514 / 42.83 | element 10 |
| 17 | -46.789 | 1.361 | 1.8075 / 35.43 | element 11 |
| 18 | -99.502 | 0.2 | air |  |
| 19 | 42.106 | 1.5 | 1.48749 / 70.44 | element 12 |
| 20 | 112.634 | d20 | air |  |
| 21 | 121.357 | 1.169 | 1.781 / 44.55 | element 13 |
| 22 | 28.75 | 1.262 | air |  |
| 23 | 109.922 | 1.097 | 1.7725 / 49.77 | element 14 |
| 24 | 29.324 | 0.01 | 1.514 / 42.83 | element 15 |
| 25 | 29.324 | 3.197 | 1.7985 / 22.6 | element 16 |
| 26 | 63.152 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 388 | mm | 1.55 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
