# Zoom lens, 8 elements, 39 to 83 mm, f/3.6 to 7.7

- lens: US4720179A/embodiment-5
- source: US4720179A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 83
- f_number: 3.6 to 7.7
- half_field_deg: 28.6 to 14.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system for use with a
compact camera". It has 8 elements with spherical surfaces only. The focal length is 39 to 83 mm at
f/3.6 to 7.7, with a half field of 28.6 to 14.6 degrees. The table gives 3 positions.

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
| 1 | 39 | 3.6 | 28.6 | 12.57 | 10.113009 |
| 2 | 55 | 5.1 | 21.4 | 7.78 | 24.684846 |
| 3 | 83 | 7.7 | 14.6 | 3.83 | 50.289441 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.834 | 1.81 | 1.6968 / 55.5 | element 1 |
| 2 | 45.134 | 1.99 | air |  |
| 3 | -22.474 | 1.41 | 1.83481 / 42.7 | element 2 |
| 4 | -151.988 | 0.34 | air |  |
| 5 | -54.518 | 7 | 1.7495 / 35.3 | element 3 |
| 6 | -25.252 | 3.65 | air |  |
| 7 | 27.066 | 4.24 | 1.51112 / 60.5 | element 4 |
| 8 | -11.617 | 2.5 | 1.80518 / 25.4 | element 5 |
| 9 | -20.16 | d9 | air |  |
| 10 | -52.175 | 3.21 | 1.80518 / 25.4 | element 6 |
| 11 | -17.297 | 1.87 | air |  |
| 12 | -15.24 | 1.63 | 1.83481 / 42.7 | element 7 |
| 13 | -57.266 | 2.53 | air |  |
| 14 | -16.722 | 1.63 | 1.834 / 37.2 | element 8 |
| 15 | -59.282 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.1 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.67 | mm | 0.0987 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 83 | mm | 0.332 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.17 | mm | 0.201 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
