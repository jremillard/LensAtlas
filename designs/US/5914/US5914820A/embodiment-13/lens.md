# Zoom lens, 12 elements, 82.5 to 55 mm, f/2.97 to 2.5

- lens: US5914820A/embodiment-13
- source: US5914820A
- example: Embodiment 13, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.5 to 55
- f_number: 2.97 to 2.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 82.5 to 55 mm at f/2.97 to 2.5. The table gives 3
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

| position | focal length | F-number | half field (deg) | d6 | d11 | d25 |
|---|---|---|---|---|---|---|
| 1 | 82.5 | 2.97 | not given | 3 | 23.041 | 13.37743 |
| 2 | 65 | 2.67 | not given | 15.766 | 9.969 | 13.377527 |
| 3 | 55 | 2.5 | not given | 26.707 | 2.5 | 13.37769 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 862.232 | 4 | 1.62041 / 60.29 | element 1 |
| 2 | 44.14 | 10 | air |  |
| 3 | -162.503 | 3 | 1.62041 / 60.29 | element 2 |
| 4 | 195.625 | 0.5 | air |  |
| 5 | 88.362 | 5 | 1.84666 / 23.82 | element 3 |
| 6 | 418.176 | d6 | air |  |
| 7 | 107.383 | 5 | 1.618 / 63.39 | element 4 |
| 8 | -111.942 | 0.5 | air |  |
| 9 | 70.519 | 3 | 1.84666 / 23.82 | element 5 |
| 10 | 37.867 | 7 | 1.618 / 63.39 | element 6 |
| 11 | -420.978 | d11 | air |  |
| 12 | 35.819 | 6 | 1.80518 / 25.43 | element 7 |
| 13 | 59.423 | 3 | air |  |
| 14 | 188.974 | 3 | 1.74 / 31.72 | element 8 |
| 15 | 36.572 | 8 | air |  |
| 16 | 536.386 | 4 | 1.84666 / 23.82 | element 9 |
| 17 | 53.063 | 20.5 | air |  |
| 18 | -1063.366 | 6 | 1.62041 / 60.29 | element 10 |
| 19 | -78.508 | 0.1 | air |  |
| 20 | -724.743 | 7.5 | 1.62041 / 60.29 | element 11 |
| 21 | -97.491 | 0.1 | air |  |
| 22 | 61.183 | 8 | 1.5168 / 64.2 | element 12 |
| 23 | 263.94 | 5 | air |  |
| 24 | infinity | 40 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.5 | mm | 0.33 | printed | lens table of Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 65 | mm | 0.26 | printed | lens table of Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 55 | mm | 0.22 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
