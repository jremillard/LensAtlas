# Zoom lens, 10 elements, 9.27 to 26.19 mm, f/2.7

- lens: US4969721A/embodiment-10
- source: US4969721A
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.27 to 26.19
- f_number: 2.7
- half_field_deg: 24.4 to 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 10 elements with
spherical surfaces only. The focal length is 9.27 to 26.19 mm at f/2.7, with a half field of 24.4 to
9.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 9.27024 | 2.7 | 24.4 | 1 | 0.6 | 15.111 | 0.124126 |
| 2 | 15.51089 | 2.7 | not given | 8.701 | 2 | 6.01 | 0.124127 |
| 3 | 26.1899 | 2.7 | 9.1 | 14.811 | 0.6 | 1.3 | 0.124122 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.6472 | 1.6 | 1.80518 / 25.43 | element 1 |
| 2 | 16.7013 | 0.28 | air |  |
| 3 | 17.5352 | 5.8 | 1.6968 / 55.52 | element 2 |
| 4 | 907.2892 | d4 | air |  |
| 5 | 120.0459 | 0.9 | 1.8061 / 40.95 | element 3 |
| 6 | 9.1514 | 2.4 | air |  |
| 7 | -17.6886 | 0.9 | 1.62374 / 47.1 | element 4 |
| 8 | 12.0419 | 2.1 | 1.80518 / 25.43 | element 5 |
| 9 | 86.2931 | d9 | air |  |
| 10 | 36.4059 | 1.6 | 1.80518 / 25.43 | element 6 |
| 11 | -195.7855 | d11 | air |  |
| 12 | infinity | 1.6 | air | stop |
| 13 | 21.5363 | 2.8 | 1.7495 / 35.27 | element 7 |
| 14 | -21.5363 | 0.28 | air |  |
| 15 | -10.8515 | 6.2 | 1.80518 / 25.43 | element 8 |
| 16 | 28.8749 | 0.32 | air |  |
| 17 | 114.8081 | 3.1 | 1.60311 / 60.7 | element 9 |
| 18 | -12.0037 | 0.15 | air |  |
| 19 | 31.5718 | 2.7 | 1.60311 / 60.7 | element 10 |
| 20 | -25.3377 | 13.15 | air |  |
| 21 | infinity | 1 | 1.51633 / 64.15 |  |
| 22 | infinity | 4.8 | 1.54771 / 62.83 |  |
| 23 | infinity | 1 | air |  |
| 24 | infinity | 0.7 | 1.51633 / 64.15 |  |
| 25 | infinity | 0.31 | air |  |
| 26 | infinity | 0.6 | 1.48749 / 70.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27024 | mm | 0.0371 | printed | lens table of Embodiment 10 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 19.21 | mm | 0.0768 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 15.51089 | mm | 0.062 | printed | lens table of Embodiment 10 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 19.21 | mm | 0.0768 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 26.1899 | mm | 0.105 | printed | lens table of Embodiment 10 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 19.21 | mm | 0.0768 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints 2ω = 18.2° ~ 48.8°, in the wrong order. The larger angle belongs to the
  short focal length.
