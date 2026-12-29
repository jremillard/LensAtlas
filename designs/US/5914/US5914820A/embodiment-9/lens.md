# Zoom lens, 13 elements, 72.4 to 48.3 mm, f/3.14 to 2.5

- lens: US5914820A/embodiment-9
- source: US5914820A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.4 to 48.3
- f_number: 3.14 to 2.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 13 elements with
spherical surfaces only. The focal length is 72.4 to 48.3 mm at f/3.14 to 2.5. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d16 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 72.4 | 3.14 | not given | 3 | 28.502 | 10 | 17.512703 |
| 2 | 59 | 2.78 | not given | 14.015 | 14.195 | 18 | 17.512309 |
| 3 | 48.3 | 2.5 | not given | 27.361 | 2.5 | 22 | 17.512002 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.274 | 3 | 1.67 / 57.07 | element 1 |
| 2 | 33.536 | 12 | air |  |
| 3 | 371.793 | 2.5 | 1.62041 / 60.29 | element 2 |
| 4 | 73.146 | 0.1 | air |  |
| 5 | 42.192 | 8 | 1.80518 / 25.43 | element 3 |
| 6 | 65.75 | d6 | air |  |
| 7 | 58.137 | 2 | 1.6398 / 34.55 | element 4 |
| 8 | 35.437 | 2 | air |  |
| 9 | 44.006 | 10 | 1.67 / 57.07 | element 5 |
| 10 | -37.614 | 2 | 1.80518 / 25.43 | element 6 |
| 11 | -71.104 | d11 | air |  |
| 12 | 60.641 | 8 | 1.80518 / 25.43 | element 7 |
| 13 | -60.526 | 2 | 1.65446 / 33.86 | element 8 |
| 14 | 57.826 | 8 | air |  |
| 15 | -79.015 | 3 | 1.7552 / 27.51 | element 9 |
| 16 | 68.547 | d16 | air |  |
| 17 | -109.689 | 3 | 1.80518 / 25.43 | element 10 |
| 18 | 288.713 | 1.5 | air |  |
| 19 | 706.125 | 13.5 | 1.62041 / 60.29 | element 11 |
| 20 | -47.094 | 0.1 | air |  |
| 21 | 144.481 | 8.5 | 1.62041 / 60.29 | element 12 |
| 22 | -238.467 | 0.1 | air |  |
| 23 | 67.736 | 9 | 1.62041 / 60.29 | element 13 |
| 24 | 243.622 | 5 | air |  |
| 25 | infinity | 40 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.4 | mm | 0.29 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 59 | mm | 0.236 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 48.3 | mm | 0.193 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
