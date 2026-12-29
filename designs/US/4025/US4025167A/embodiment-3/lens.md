# Zoom lens, 15 elements, 87 to 250 mm, f/5

- lens: US4025167A/embodiment-3
- source: US4025167A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 87 to 250
- f_number: 5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Telephoto-type zoom lens system". It has
15 elements with spherical surfaces only. The focal length is 87 to 250 mm at f/5. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d15 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 87 | 5 | not given | 2.46 | 44.4 | 15.49 | 57.363946 |
| 2 | 151.4 | 5 | not given | 32.07 | 27.39 | 2.89 | 57.359665 |
| 3 | 250 | 5 | not given | 47.85 | 1.34 | 13.16 | 57.350448 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 168.255 | 6.25 | 1.48749 / 70.2 | element 1 |
| 2 | -281.979 | 0.58 | air |  |
| 3 | 118.717 | 5.78 | 1.62041 / 60.3 | element 2 |
| 4 | -221.405 | 2.4 | 1.78472 / 25.7 | element 3 |
| 5 | 660.538 | d5 | air |  |
| 6 | -1282.312 | 1.7 | 1.56873 / 63.2 | element 4 |
| 7 | 76.677 | 1.5 | air |  |
| 8 | 724.782 | 4 | 1.7618 / 27.1 | element 5 |
| 9 | -51.197 | 1.5 | 1.62299 / 58.1 | element 6 |
| 10 | 68.079 | 4.5 | air |  |
| 11 | -46.316 | 1.7 | 1.56384 / 60.8 | element 7 |
| 12 | -362.073 | d12 | air |  |
| 13 | 169.497 | 5.5 | 1.618 / 63.4 | element 8 |
| 14 | -35.277 | 1.5 | 1.72342 / 38 | element 9 |
| 15 | -89.281 | d15 | air |  |
| 16 | 38.913 | 5.67 | 1.49831 / 65 | element 10 |
| 17 | -1163.867 | 0.6 | air |  |
| 18 | 32.727 | 8.61 | 1.54739 / 53.6 | element 11 |
| 19 | -115.565 | 0.93 | air |  |
| 20 | -107.421 | 2.52 | 1.8061 / 40.9 | element 12 |
| 21 | 26.47 | 39 | air |  |
| 22 | 101.95 | 7.17 | 1.59551 / 39.2 | element 13 |
| 23 | -38.878 | 0.99 | air |  |
| 24 | -36.391 | 2.05 | 1.72 / 43.7 | element 14 |
| 25 | 68.425 | 7.5 | air |  |
| 26 | 73.111 | 5.61 | 1.55671 / 58.6 | element 15 |
| 27 | -107.04 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 87 | mm | 0.348 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 151.4 | mm | 0.606 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 250 | mm | 1 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
