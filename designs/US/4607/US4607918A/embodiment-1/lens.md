# Zoom lens, 8 elements, 36 to 67.9 mm, f/2.8

- lens: US4607918A/embodiment-1
- source: US4607918A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36 to 67.9
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements with
spherical surfaces only. The focal length is 36 to 67.9 mm at f/2.8. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 36 | 2.8 | not given | 51.81 | 40.394315 |
| 2 | 67.9 | 2.8 | not given | 0.97 | 59.459021 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.212 | 2.27 | 1.71736 / 29.51 | element 1 |
| 2 | 28.319 | 9.57 | air |  |
| 3 | -166.359 | 1.61 | 1.77251 / 49.66 | element 2 |
| 4 | 100.97 | 2.72 | air |  |
| 5 | 52.881 | 5.56 | 1.78471 / 26.22 | element 3 |
| 6 | 883.234 | d6 | air |  |
| 7 | 102.616 | 4.06 | 1.617 / 62.79 | element 4 |
| 8 | -110.285 | 0.1 | air |  |
| 9 | 25.653 | 6.85 | 1.62299 / 58.14 | element 5 |
| 10 | 308.903 | 5.81 | air |  |
| 11 | -71.429 | 5.92 | 1.71736 / 29.51 | element 6 |
| 12 | 23.314 | 4 | air |  |
| 13 | 110.651 | 7.99 | 1.713 / 53.84 | element 7 |
| 14 | -23.289 | 1.27 | air |  |
| 15 | -21.858 | 1.5 | 1.744 / 44.73 | element 8 |
| 16 | -40.239 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 67.9 | mm | 0.272 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
