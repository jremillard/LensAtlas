# Zoom lens, 8 elements, 39 to 73 mm, f/3.5 to 6.6

- lens: US4720179A/embodiment-3
- source: US4720179A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39 to 73
- f_number: 3.5 to 6.6
- half_field_deg: 28.6 to 16.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system for use with a
compact camera". It has 8 elements with spherical surfaces only. The focal length is 39 to 73 mm at
f/3.5 to 6.6, with a half field of 28.6 to 16.6 degrees. The table gives 2 positions.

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
| 1 | 39 | 3.5 | 28.6 | 11.12 | 10.3992 |
| 2 | 73 | 6.6 | 16.6 | 2.773 | 43.261977 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.091 | 2.13 | 1.6968 / 55.5 | element 1 |
| 2 | 46.182 | 1.755 | air |  |
| 3 | -24.112 | 1.3 | 1.834 / 37.2 | element 2 |
| 4 | 126.183 | 2.374 | air |  |
| 5 | -55.46 | 1.885 | 1.762 / 40.1 | element 3 |
| 6 | -22.881 | 3.755 | air |  |
| 7 | 27.881 | 3.857 | 1.54814 / 45.8 | element 4 |
| 8 | -11.4 | 1.3 | 1.80518 / 25.4 | element 5 |
| 9 | -20.767 | d9 | air |  |
| 10 | -35.55 | 2.86 | 1.80518 / 25.4 | element 6 |
| 11 | -16.324 | 2.217 | air |  |
| 12 | -14.398 | 1.5 | 1.834 / 37.2 | element 7 |
| 13 | -35.945 | 1.996 | air |  |
| 14 | -16.707 | 1.5 | 1.834 / 37.2 | element 8 |
| 15 | -53.051 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.4 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 73 | mm | 0.292 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.26 | mm | 0.173 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
