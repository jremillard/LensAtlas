# Zoom lens, 16 elements, 81.63 to 195 mm, f/2.8

- lens: US5572276A/embodiment-2
- source: US5572276A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 16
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
lens". It has 16 elements with spherical surfaces only. The focal length is 81.63 to 195 mm at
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

| position | focal length | F-number | half field (deg) | d8 | d15 | d20 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 81.63 | 2.8 | 15.2 | 2.81 | 33.85 | 10.58 | 43.502168 |
| 2 | 135 | 2.8 | 9 | 27.34 | 18.74 | 1.16 | 43.504139 |
| 3 | 195 | 2.8 | 6.2 | 37.15 | 2.5 | 7.59 | 43.4958 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 135.202 | 4.39 | 1.51633 / 64.1 | element 1 |
| 2 | 218.808 | 0.2 | air |  |
| 3 | 153.309 | 3.4 | 1.80518 / 25.4 | element 2 |
| 4 | 90.799 | 16.92 | air |  |
| 5 | 96.331 | 11.21 | 1.43875 / 95 | element 3 |
| 6 | -534.222 | 0.1 | air |  |
| 7 | 90.859 | 9.47 | 1.497 / 81.6 | element 4 |
| 8 | 3738.938 | d8 | air |  |
| 9 | 203.381 | 1.8 | 1.51633 / 64.1 | element 5 |
| 10 | 49.29 | 7.31 | air |  |
| 11 | -100.848 | 1.7 | 1.6968 / 55.5 | element 6 |
| 12 | 40.88 | 6.57 | 1.80518 / 25.4 | element 7 |
| 13 | -2463.027 | 2.39 | air |  |
| 14 | -83.113 | 1.7 | 1.804 / 46.6 | element 8 |
| 15 | 202.763 | d15 | air |  |
| 16 | 540.384 | 4.55 | 1.6968 / 55.5 | element 9 |
| 17 | -80.606 | 0.2 | air |  |
| 18 | 90.812 | 6.8 | 1.51633 / 64.1 | element 10 |
| 19 | -71.066 | 1.7 | 1.80518 / 25.4 | element 11 |
| 20 | -537.668 | d20 | air |  |
| 21 | 38.217 | 4.49 | 1.48749 / 70.2 | element 12 |
| 22 | 78.07 | 0.1 | air |  |
| 23 | 31.234 | 4.45 | 1.497 / 81.6 | element 13 |
| 24 | 51.594 | 11.41 | air |  |
| 25 | 78.207 | 2.06 | 1.83481 / 42.7 | element 14 |
| 26 | 24.95 | 19.58 | air |  |
| 27 | 44.116 | 5.84 | 1.54072 / 47.2 | element 15 |
| 28 | -86.632 | 12.92 | air |  |
| 29 | -43.584 | 1.5 | 1.8061 / 33.3 | element 16 |
| 30 | -96.244 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 81.63 | mm | 0.327 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
