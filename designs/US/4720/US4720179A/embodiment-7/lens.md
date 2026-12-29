# Zoom lens, 8 elements, 39 to 97 mm, f/3.6 to 9

- lens: US4720179A/embodiment-7
- source: US4720179A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 97
- f_number: 3.6 to 9
- half_field_deg: 28.5 to 12.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system for use with a
compact camera". It has 8 elements with spherical surfaces only. The focal length is 39 to 97 mm at
f/3.6 to 9, with a half field of 28.5 to 12.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 39 | 3.6 | 28.5 | 13.62 | 10.138252 |
| 2 | 60 | 5.6 | 19.8 | 7.89 | 29.094228 |
| 3 | 97 | 9 | 12.6 | 3.84 | 62.44394 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.072 | 1.74 | 1.6968 / 55.5 | element 1 |
| 2 | 64.653 | 1.94 | air |  |
| 3 | -19.914 | 1.41 | 1.83481 / 42.7 | element 2 |
| 4 | -104.19 | 0.32 | air |  |
| 5 | -49.065 | 7 | 1.72342 / 38 | element 3 |
| 6 | -22.868 | 2.52 | air |  |
| 7 | 31.048 | 4.38 | 1.51454 / 54.7 | element 4 |
| 8 | -11.289 | 2.5 | 1.80518 / 25.4 | element 5 |
| 9 | -19.137 | d9 | air |  |
| 10 | -67.801 | 3.41 | 1.80518 / 25.4 | element 6 |
| 11 | -17.895 | 1.51 | air |  |
| 12 | -16.677 | 1.63 | 1.834 / 37.2 | element 7 |
| 13 | -75.103 | 2.91 | air |  |
| 14 | -16.113 | 1.63 | 1.834 / 37.2 | element 8 |
| 15 | -65.812 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.1 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens table of Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.99 | mm | 0.116 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 97 | mm | 0.388 | printed | lens table of Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 62.28 | mm | 0.249 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
