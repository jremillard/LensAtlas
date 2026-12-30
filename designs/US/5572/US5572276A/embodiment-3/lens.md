# Zoom lens, 17 elements, 81.63 to 195 mm, f/2.8

- lens: US5572276A/embodiment-3
- source: US5572276A
- example: Embodiment 3, in text.md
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
| 1 | 81.63 | 2.8 | 15.2 | 2.81 | 39 | 6.5 | 43.577708 |
| 2 | 135 | 2.8 | 9 | 25.04 | 21.26 | 2.01 | 43.581145 |
| 3 | 195 | 2.8 | 6.2 | 34.48 | 2.5 | 11.33 | 43.581235 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 136.121 | 4.64 | 1.51633 / 64.1 | element 1 |
| 2 | 214.593 | 0.2 | air |  |
| 3 | 154.153 | 3.4 | 1.80518 / 25.4 | element 2 |
| 4 | 91.146 | 16.76 | air |  |
| 5 | 101.22 | 12.45 | 1.43875 / 95 | element 3 |
| 6 | -462.517 | 0.1 | air |  |
| 7 | 91.133 | 10.86 | 1.497 / 81.6 | element 4 |
| 8 | -4104.495 | d8 | air |  |
| 9 | 211.831 | 2 | 1.55963 / 61.2 | element 5 |
| 10 | 54.634 | 5.93 | air |  |
| 11 | -152.097 | 2 | 1.7725 / 49.6 | element 6 |
| 12 | 37.951 | 7.52 | 1.80518 / 25.4 | element 7 |
| 13 | -2240.025 | 2.89 | air |  |
| 14 | -77.944 | 2 | 1.804 / 46.6 | element 8 |
| 15 | 336.807 | d15 | air |  |
| 16 | 757.741 | 4.31 | 1.6968 / 55.5 | element 9 |
| 17 | -94.215 | 0.2 | air |  |
| 18 | 101.611 | 6.28 | 1.51633 / 64.1 | element 10 |
| 19 | -87.332 | 2 | 1.80518 / 25.4 | element 11 |
| 20 | -676.414 | d20 | air |  |
| 21 | 35.754 | 6.43 | 1.48749 / 70.2 | element 12 |
| 22 | 179.89 | 0.1 | air |  |
| 23 | 27.141 | 6.05 | 1.497 / 81.6 | element 13 |
| 24 | 67.943 | 5.26 | air |  |
| 25 | 96.959 | 2.06 | 1.83481 / 42.7 | element 14 |
| 26 | 22.116 | 23.31 | air |  |
| 27 | -233.889 | 4.07 | 1.54072 / 47.2 | element 15 |
| 28 | -36.129 | 5.1 | air |  |
| 29 | -26.444 | 1.5 | 1.6968 / 55.5 | element 16 |
| 30 | -96.667 | 0.1 | air |  |
| 31 | 52.77 | 4.16 | 1.58913 / 61.2 | element 17 |
| 32 | 1921.537 | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 81.63 | mm | 0.327 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
