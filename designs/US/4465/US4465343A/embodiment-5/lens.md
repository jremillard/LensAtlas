# Zoom lens, 12 elements, 24.5 to 49.1 mm, f/4

- lens: US4465343A/embodiment-5
- source: US4465343A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 12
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

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 12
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

| position | focal length | F-number | half field (deg) | d8 | d19 | d22 |
|---|---|---|---|---|---|---|
| 1 | 24.5 | 4 | 42 | 24.13 | 1 | 36.838466 |
| 2 | 35 | 4 | not given | 10.24 | 6.02 | 43.346329 |
| 3 | 49.1 | 4 | 32 | 1 | 14.3 | 51.920988 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.532 | 4.5 | 1.60311 / 60.7 | element 1 |
| 2 | 292.799 | 0.18 | air |  |
| 3 | 39.109 | 1.4 | 1.7885 / 45.7 | element 2 |
| 4 | 18.799 | 8.2 | air |  |
| 5 | 268.43 | 1.2 | 1.7885 / 45.7 | element 3 |
| 6 | 28.012 | 7.38 | air |  |
| 7 | 30.42 | 3.5 | 1.75 / 25.1 | element 4 |
| 8 | 57.9 | d8 | air |  |
| 9 | 62.519 | 2.3 | 1.60311 / 60.7 | element 5 |
| 10 | -258.303 | 0.1 | air |  |
| 11 | 28.882 | 2.8 | 1.60311 / 60.7 | element 6 |
| 12 | 64.292 | 0.1 | air |  |
| 13 | 24.409 | 2.6 | 1.7425 / 52.5 | element 7 |
| 14 | 60.125 | 4 | air |  |
| 15 | -75.34 | 2.3 | 1.80518 / 25.4 | element 8 |
| 16 | -24.909 | 0.8 | 1.7569 / 29.7 | element 9 |
| 17 | 19.844 | 2.4 | air |  |
| 18 | 331.597 | 3.3 | 1.6 / 64.4 | element 10 |
| 19 | -25.033 | d19 | air |  |
| 20 | 55.999 | 2.8 | 1.48749 / 70.1 | element 11 |
| 21 | -51.071 | 1 | 1.6398 / 34.6 | element 12 |
| 22 | -306.497 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.5 | mm | 0.098 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 49.1 | mm | 0.196 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
