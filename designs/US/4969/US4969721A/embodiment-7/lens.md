# Zoom lens, 11 elements, 8.24 to 23.28 mm, f/2.8

- lens: US4969721A/embodiment-7
- source: US4969721A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.24 to 23.28
- f_number: 2.8
- half_field_deg: 27 to 10.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 11 elements with
spherical surfaces only. The focal length is 8.24 to 23.28 mm at f/2.8, with a half field of 27 to
10.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 8.24 | 2.8 | 27 | 0.6 | 0.93 | 13.732 | 0.239669 |
| 2 | 13.85 | 2.8 | not given | 7.689 | 2.138 | 5.436 | 0.239301 |
| 3 | 23.28 | 2.8 | 10.25 | 13.162 | 0.8 | 1.3 | 0.239612 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.2004 | 1.6 | 1.84666 / 23.78 | element 1 |
| 2 | 38.6631 | 4.1 | 1.60311 / 60.7 | element 2 |
| 3 | -296.7193 | 0.15 | air |  |
| 4 | 25.2092 | 3.6 | 1.713 / 53.84 | element 3 |
| 5 | 96.0259 | d5 | air |  |
| 6 | 42.4751 | 0.9 | 1.834 / 37.16 | element 4 |
| 7 | 8.9245 | 3.2 | air |  |
| 8 | -14.4872 | 0.9 | 1.6968 / 55.52 | element 5 |
| 9 | 13.1736 | 2.1 | 1.84666 / 23.78 | element 6 |
| 10 | 99.334 | d10 | air |  |
| 11 | 38.3565 | 1.6 | 1.84666 / 23.78 | element 7 |
| 12 | -147.1026 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 12.2431 | 6.0144 | 1.762 / 40.1 | element 8 |
| 15 | -28.0696 | 0.27 | air |  |
| 16 | -12.3996 | 1.4455 | 1.84666 / 23.78 | element 9 |
| 17 | 12.7019 | 2.8178 | air |  |
| 18 | 52.4534 | 3.5 | 1.6968 / 55.52 | element 10 |
| 19 | -12.2285 | 0.15 | air |  |
| 20 | 30.2496 | 2.5 | 1.6968 / 55.52 | element 11 |
| 21 | -43.465 | 4.5 | air |  |
| 22 | infinity | 7.9 | 1.51633 / 64.15 |  |
| 23 | infinity | 1.2 | 1.51633 / 64.15 |  |
| 24 | infinity | 5.1 | 1.54771 / 62.83 |  |
| 25 | infinity | 0.9 | air |  |
| 26 | infinity | 0.7 | 1.51633 / 64.15 |  |
| 27 | infinity | 0.31 | air |  |
| 28 | infinity | 0.6 | 1.48749 / 70.2 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.24 | mm | 0.033 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 13.85 | mm | 0.0554 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 23.28 | mm | 0.0931 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
