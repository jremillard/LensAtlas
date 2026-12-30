# Zoom lens, 16 elements, 81.63 to 196 mm, f/2.8

- lens: US5572276A/table-1
- source: US5572276A
- example: Table 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 81.63 to 196
- f_number: 2.8
- half_field_deg: 15.2 to 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Inner focus type telephoto zoom
lens". It has 16 elements with spherical surfaces only. The focal length is 81.63 to 196 mm at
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

| position | focal length | F-number | half field (deg) | d8 | d15 | d20 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 81.63 | 2.8 | 15.2 | 2.81 | 32.51 | 7.72 | 47.485161 |
| 2 | 135 | 2.8 | 9 | 23.7 | 18.04 | 1.3 | 47.488964 |
| 3 | 196 | 2.8 | 6.2 | 32.73 | 2.25 | 8.06 | 47.485773 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.083 | 5.95 | 1.497 / 81.6 | element 1 |
| 2 | 208.772 | 0.2 | air |  |
| 3 | 129.5 | 3 | 1.78472 / 25.7 | element 2 |
| 4 | 79.734 | 13.86 | air |  |
| 5 | 91.263 | 10.66 | 1.43875 / 95 | element 3 |
| 6 | -607.556 | 0.1 | air |  |
| 7 | 84.915 | 8.39 | 1.497 / 81.6 | element 4 |
| 8 | 1637.523 | d8 | air |  |
| 9 | -3983.565 | 2 | 1.51633 / 64.1 | element 5 |
| 10 | 37.251 | 7.01 | air |  |
| 11 | -109.148 | 1.5 | 1.6968 / 55.5 | element 6 |
| 12 | 39.495 | 6.39 | 1.80518 / 25.4 | element 7 |
| 13 | 1453.456 | 3.4 | air |  |
| 14 | -61.336 | 1.6 | 1.804 / 46.6 | element 8 |
| 15 | -210.43 | d15 | air |  |
| 16 | 681.629 | 4.16 | 1.6968 / 55.5 | element 9 |
| 17 | -92.242 | 0.2 | air |  |
| 18 | 106.306 | 6.83 | 1.51633 / 64.1 | element 10 |
| 19 | -68.751 | 1.7 | 1.80518 / 25.4 | element 11 |
| 20 | -241.65 | d20 | air |  |
| 21 | 43.113 | 5.89 | 1.497 / 81.6 | element 12 |
| 22 | 254.971 | 0.1 | air |  |
| 23 | 31.776 | 4.88 | 1.48749 / 70.2 | element 13 |
| 24 | 62.883 | 2.5 | 1.80518 / 25.4 | element 14 |
| 25 | 60.494 | 7.88 | air |  |
| 26 | 69.278 | 2.06 | 1.83481 / 42.7 | element 15 |
| 27 | 22.314 | 38.09 | air |  |
| 28 | 53.028 | 4.66 | 1.48749 / 70.2 | element 16 |
| 29 | 1621.579 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 81.63 | mm | 0.327 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 196 | mm | 0.784 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
