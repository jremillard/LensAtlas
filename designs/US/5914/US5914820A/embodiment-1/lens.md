# Zoom lens, 12 elements, 72.4 to 48.3 mm, f/2.97 to 2.5

- lens: US5914820A/embodiment-1
- source: US5914820A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.4 to 48.3
- f_number: 2.97 to 2.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 72.4 to 48.3 mm at f/2.97 to 2.5. The table gives 3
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

| position | focal length | F-number | half field (deg) | d6 | d12 | d16 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 72.4 | 2.97 | not given | 3 | 27.918 | 16 | 7.823162 |
| 2 | 59 | 2.67 | not given | 19.734 | 13.75 | 23 | 7.823006 |
| 3 | 48.3 | 2.5 | not given | 40.232 | 2.5 | 30 | 7.822286 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 316.464 | 2.5 | 1.62041 / 60.29 | element 1 |
| 2 | 51.034 | 8.5 | air |  |
| 3 | -1109.915 | 2.5 | 1.62041 / 60.29 | element 2 |
| 4 | 65.867 | 2 | air |  |
| 5 | 63.217 | 6.5 | 1.70055 / 30.11 | element 3 |
| 6 | 617.791 | d6 | air |  |
| 7 | 54.458 | 5 | 1.6228 / 56.88 | element 4 |
| 8 | -1107.003 | 3 | air |  |
| 9 | 74.844 | 3 | 1.80518 / 25.43 | element 5 |
| 10 | 33.417 | 2 | air |  |
| 11 | 38.958 | 5 | 1.6228 / 56.88 | element 6 |
| 12 | -412.104 | d12 | air |  |
| 13 | 57.598 | 6 | 1.7552 / 27.51 | element 7 |
| 14 | 79.864 | 5 | air |  |
| 15 | -1091.012 | 3 | 1.65446 / 33.86 | element 8 |
| 16 | 52.634 | d16 | air |  |
| 17 | -81.266 | 2.5 | 1.65446 / 33.86 | element 9 |
| 18 | 160.749 | 4 | air |  |
| 19 | -517.221 | 8 | 1.62041 / 60.29 | element 10 |
| 20 | -48.41 | 0.1 | air |  |
| 21 | 129.16 | 7 | 1.62041 / 60.29 | element 11 |
| 22 | -276.582 | 0.1 | air |  |
| 23 | 53.499 | 7 | 1.62041 / 60.29 | element 12 |
| 24 | 128.208 | 5 | air |  |
| 25 | infinity | 40 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.4 | mm | 0.29 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 59 | mm | 0.236 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 48.3 | mm | 0.193 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
