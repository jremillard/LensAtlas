# Zoom lens, 17 elements, 81.63 to 195 mm, f/2.8

- lens: US5572276A/embodiment-4
- source: US5572276A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 81.63 to 195
- f_number: 2.8
- half_field_deg: 15.2 to 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Inner focus type telephoto zoom
lens". It has 17 elements with spherical surfaces only. The focal length is 81.63 to 195 mm at
f/2.8, with a half field of 15.2 to 6.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d20 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 81.63 | 2.8 | 15.2 | 2.81 | 33.83 | 8.43 | 48.523626 |
| 2 | 135 | 2.8 | 9 | 25.07 | 18.69 | 1.31 | 48.523193 |
| 3 | 195 | 2.8 | 6.2 | 34.35 | 2.5 | 8.22 | 48.543988 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.635 | 4.85 | 1.51633 / 64.1 | element 1 |
| 2 | 189.499 | 0.2 | air |  |
| 3 | 137.171 | 3.4 | 1.80518 / 25.4 | element 2 |
| 4 | 83.512 | 15.86 | air |  |
| 5 | 94.213 | 10.73 | 1.43875 / 95 | element 3 |
| 6 | -510.491 | 0.1 | air |  |
| 7 | 89.767 | 9.13 | 1.497 / 81.6 | element 4 |
| 8 | 39768.469 | d8 | air |  |
| 9 | 259.376 | 2 | 1.55963 / 61.2 | element 5 |
| 10 | 51.648 | 5.39 | air |  |
| 11 | -156.469 | 2 | 1.7725 / 49.6 | element 6 |
| 12 | 35.008 | 8.15 | 1.80518 / 25.4 | element 7 |
| 13 | 5410.398 | 2.8 | air |  |
| 14 | -71.88 | 2 | 1.804 / 46.6 | element 8 |
| 15 | 349.621 | d15 | air |  |
| 16 | 5929.261 | 4.53 | 1.6968 / 55.5 | element 9 |
| 17 | -78.971 | 0.2 | air |  |
| 18 | 82.137 | 6.88 | 1.51633 / 64.1 | element 10 |
| 19 | -82.137 | 2 | 1.80518 / 25.4 | element 11 |
| 20 | -855.134 | d20 | air |  |
| 21 | 53.074 | 4.19 | 1.48749 / 70.2 | element 12 |
| 22 | 147.839 | 0.1 | air |  |
| 23 | 29.898 | 6.96 | 1.497 / 81.6 | element 13 |
| 24 | 124.548 | 10.77 | air |  |
| 25 | 201.633 | 2.06 | 1.83481 / 42.7 | element 14 |
| 26 | 23.571 | 12.05 | air |  |
| 27 | -69.666 | 2.64 | 1.54072 / 47.2 | element 15 |
| 28 | -39.948 | 14.01 | air |  |
| 29 | -35.518 | 2 | 1.6968 / 55.5 | element 16 |
| 30 | -49.782 | 0.1 | air |  |
| 31 | 54.675 | 4.82 | 1.58913 / 61.2 | element 17 |
| 32 | -1330.563 | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 81.63 | mm | 0.327 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
