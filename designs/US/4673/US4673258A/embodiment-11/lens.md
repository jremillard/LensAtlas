# Zoom lens, 9 elements, 76.5 to 147 mm, f/4.6

- lens: US4673258A/embodiment-11
- source: US4673258A
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 9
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
has 9 elements with spherical surfaces only. The focal length is 76.5 to 147 mm at f/4.6. The table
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

| position | focal length | F-number | half field (deg) | d4 | d8 | d14 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 76.5 | 4.6 | not given | 4.3 | 19.772 | 19.034 | 36.939163 |
| 2 | 100 | 4.6 | not given | 17.34 | 13.25 | 12.517 | 49.978559 |
| 3 | 147 | 4.6 | not given | 39.106 | 2.5 | 1.5 | 71.749327 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.307 | 1.8 | 1.80518 / 25.43 | element 1 |
| 2 | 40.244 | 1 | air |  |
| 3 | 42.411 | 4.5 | 1.6968 / 56.47 | element 2 |
| 4 | 1330.051 | d4 | air |  |
| 5 | -39.29 | 1.4 | 1.618 / 63.45 | element 3 |
| 6 | 107.215 | 1.061 | air |  |
| 7 | -1030.577 | 2.5 | 1.80518 / 25.43 | element 4 |
| 8 | -98.485 | d8 | air |  |
| 9 | -159.213 | 2.5 | 1.618 / 63.45 | element 5 |
| 10 | -44.606 | 0.12 | air |  |
| 11 | 75.214 | 4.3 | 1.62041 / 60.29 | element 6 |
| 12 | -28.81 | 0.7 | air |  |
| 13 | -27.028 | 1.2 | 1.84666 / 23.88 | element 7 |
| 14 | -52.076 | d14 | air |  |
| 15 | -139.636 | 3.3 | 1.80518 / 25.43 | element 8 |
| 16 | -31.626 | 1.8 | 1.66892 / 45.01 | element 9 |
| 17 | 39.183 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.5 | mm | 0.306 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 147 | mm | 0.588 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
