# Zoom lens, 14 elements, 24.5 to 49 mm, f/3.5

- lens: US4465343A/embodiment-2
- source: US4465343A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.5 to 49
- f_number: 3.5
- half_field_deg: 42 to 32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 14
elements with spherical surfaces only. The focal length is 24.5 to 49 mm at f/3.5, with a half field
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

| position | focal length | F-number | half field (deg) | d11 | d22 | d25 |
|---|---|---|---|---|---|---|
| 1 | 24.5 | 3.5 | 42 | 24.33 | 1 | 38.091573 |
| 2 | 35 | 3.5 | not given | 10.32 | 5.97 | 44.594203 |
| 3 | 49 | 3.5 | 32 | 1 | 14.04 | 53.161519 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.532 | 4.5 | 1.60311 / 60.7 | element 1 |
| 2 | 333.478 | 0.18 | air |  |
| 3 | 41.242 | 1.4 | 1.7885 / 45.7 | element 2 |
| 4 | 17.833 | 8.2 | air |  |
| 5 | 112.777 | 1.2 | 1.78831 / 47.3 | element 3 |
| 6 | 27.174 | 3.8 | air |  |
| 7 | -240.697 | 2.3 | 1.7106 / 43.3 | element 4 |
| 8 | -118.251 | 0.8 | 1.6405 / 60.1 | element 5 |
| 9 | 145.701 | 0.2 | air |  |
| 10 | 30.759 | 3.5 | 1.71736 / 29.4 | element 6 |
| 11 | 149.922 | d11 | air |  |
| 12 | 63.142 | 2.3 | 1.6 / 64.4 | element 7 |
| 13 | -396.135 | 0.1 | air |  |
| 14 | 28.631 | 2.8 | 1.6 / 64.4 | element 8 |
| 15 | 67.091 | 0.1 | air |  |
| 16 | 24.109 | 2.6 | 1.72 / 54.7 | element 9 |
| 17 | 58.24 | 4 | air |  |
| 18 | -69.197 | 2.3 | 1.80518 / 25.4 | element 10 |
| 19 | -25.828 | 0.8 | 1.7569 / 29.7 | element 11 |
| 20 | 20.042 | 2.4 | air |  |
| 21 | 137.27 | 3.3 | 1.6 / 64.4 | element 12 |
| 22 | -25.178 | d22 | air |  |
| 23 | 70.276 | 2.2 | 1.48749 / 70.1 | element 13 |
| 24 | -70.387 | 0.8 | 1.6398 / 34.6 | element 14 |
| 25 | -241.748 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.5 | mm | 0.098 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 49 | mm | 0.196 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
