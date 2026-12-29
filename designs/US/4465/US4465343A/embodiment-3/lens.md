# Zoom lens, 11 elements, 24.5 to 49.1 mm, f/4

- lens: US4465343A/embodiment-3
- source: US4465343A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.5 to 49.1
- f_number: 4
- half_field_deg: 42 to 32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 11
elements with spherical surfaces only. The focal length is 24.5 to 49.1 mm at f/4, with a half field
of 42 to 32 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d18 | d21 |
|---|---|---|---|---|---|---|
| 1 | 24.5 | 4 | 42 | 24.08 | 3.57 | 33.768492 |
| 2 | 35 | 4 | not given | 10.21 | 8.75 | 40.302048 |
| 3 | 49.1 | 4 | 32 | 1 | 17.49 | 48.885741 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.532 | 4.5 | 1.60311 / 60.7 | element 1 |
| 2 | 370.171 | 0.18 | air |  |
| 3 | 53.947 | 1.4 | 1.7885 / 45.7 | element 2 |
| 4 | 19.655 | 8.2 | air |  |
| 5 | 203.092 | 1.2 | 1.7885 / 45.7 | element 3 |
| 6 | 27.921 | 5.46 | air |  |
| 7 | 30.078 | 3.5 | 1.75 / 25.1 | element 4 |
| 8 | 71.061 | d8 | air |  |
| 9 | 61.542 | 2.64 | 1.60311 / 60.7 | element 5 |
| 10 | -101.673 | 0.1 | air |  |
| 11 | 22.82 | 3.11 | 1.60311 / 60.7 | element 6 |
| 12 | 58.318 | 3.35 | air |  |
| 13 | 30.599 | 2 | 1.72 / 50.3 | element 7 |
| 14 | 59.932 | 2 | air |  |
| 15 | -52.467 | 2.8 | 1.74 / 28.3 | element 8 |
| 16 | 21.308 | 2.1 | air |  |
| 17 | -817.734 | 3.4 | 1.56567 / 43 | element 9 |
| 18 | -21.194 | d18 | air |  |
| 19 | 48.178 | 3.52 | 1.60311 / 60.7 | element 10 |
| 20 | -74.152 | 0.8 | 1.64769 / 33.9 | element 11 |
| 21 | 179.878 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.5 | mm | 0.098 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 49.1 | mm | 0.196 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
