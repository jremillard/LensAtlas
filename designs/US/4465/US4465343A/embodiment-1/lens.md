# Zoom lens, 14 elements, 28.5 to 49 mm, f/2.8

- lens: US4465343A/embodiment-1
- source: US4465343A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.5 to 49
- f_number: 2.8
- half_field_deg: 37.5 to 31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 14
elements with spherical surfaces only. The focal length is 28.5 to 49 mm at f/2.8, with a half field
of 37.5 to 31 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d22 | d25 |
|---|---|---|---|---|---|---|
| 1 | 28.5 | 2.8 | 37.5 | 18.58 | 1.95 | 38.285026 |
| 2 | 35 | 2.8 | not given | 10.28 | 1 | 44.795001 |
| 3 | 49 | 2.8 | 31 | 1 | 8.86 | 53.357829 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.532 | 4.5 | 1.60311 / 60.7 | element 1 |
| 2 | 359.143 | 0.18 | air |  |
| 3 | 42.817 | 1.4 | 1.7885 / 45.7 | element 2 |
| 4 | 18.067 | 8.2 | air |  |
| 5 | 5611.894 | 1.2 | 1.78831 / 47.3 | element 3 |
| 6 | 38.764 | 3.8 | air |  |
| 7 | -852.399 | 2.3 | 1.7106 / 43.3 | element 4 |
| 8 | -58.054 | 0.8 | 1.6405 / 60.1 | element 5 |
| 9 | 210.511 | 0.2 | air |  |
| 10 | 32.986 | 3.5 | 1.71736 / 29.4 | element 6 |
| 11 | 85.544 | d11 | air |  |
| 12 | 82.43 | 2.8 | 1.6 / 64.4 | element 7 |
| 13 | -124.479 | 0.1 | air |  |
| 14 | 25.134 | 3.36 | 1.6 / 64.4 | element 8 |
| 15 | 74.138 | 0.1 | air |  |
| 16 | 29.361 | 3.15 | 1.72 / 54.7 | element 9 |
| 17 | 70.717 | 4 | air |  |
| 18 | -69.099 | 2.94 | 1.80518 / 25.4 | element 10 |
| 19 | -28.875 | 0.8 | 1.7569 / 29.7 | element 11 |
| 20 | 20.097 | 3.92 | air |  |
| 21 | 286.166 | 3.85 | 1.6228 / 57 | element 12 |
| 22 | -26.711 | d22 | air |  |
| 23 | 53.036 | 2.8 | 1.48749 / 70.1 | element 13 |
| 24 | -78.454 | 0.8 | 1.6398 / 34.6 | element 14 |
| 25 | 4230.541 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.5 | mm | 0.114 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 49 | mm | 0.196 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
