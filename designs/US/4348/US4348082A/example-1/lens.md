# Zoom lens, 13 elements, 36 to 102 mm, f/3.5 to 4

- lens: US4348082A/example-1
- source: US4348082A
- example: Example 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102
- f_number: 3.5 to 4
- half_field_deg: 32 to 11.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogalu Kogyo Kabushiki Kaisha from the patent "Zoom lens having high zoom ratio
including wide angle range". It has 13 elements with spherical surfaces only. The focal length is 36
to 102 mm at f/3.5 to 4, with a half field of 32 to 11.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d24 |
|---|---|---|---|---|---|---|
| 1 | 36 | 3.5 | 32 | 1.57 | 25.88 | 56.694559 |
| 2 | 50 | 3.9 | not given | 8.89 | 18.56 | 62.14684 |
| 3 | 102 | 4 | 11.2 | 23.5 | 3.95 | 70.342708 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.075 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 47.054 | 11 | 1.64 / 60.1 | element 2 |
| 3 | -395.19 | 0.22 | air |  |
| 4 | 61.818 | 4.67 | 1.64 / 60.1 | element 3 |
| 5 | 182.624 | d5 | air |  |
| 6 | 104.352 | 1.45 | 1.883 / 40.8 | element 4 |
| 7 | 26.817 | 4.97 | air |  |
| 8 | -49.373 | 1.39 | 1.6968 / 56.5 | element 5 |
| 9 | 20.728 | 2.03 | air |  |
| 10 | 25.443 | 3 | 1.84666 / 23.9 | element 6 |
| 11 | 97.28 | d11 | air |  |
| 12 | -59.292 | 2.21 | 1.51118 / 51 | element 7 |
| 13 | -46.658 | 0.28 | air |  |
| 14 | 223.96 | 2.42 | 1.59551 / 39.2 | element 8 |
| 15 | -64.805 | 0.1 | air |  |
| 16 | 24.003 | 3.81 | 1.80518 / 28 | element 9 |
| 17 | 154.889 | 1.77 | air |  |
| 18 | -83.886 | 2 | 1.80518 / 25.4 | element 10 |
| 19 | 33.658 | 5.35 | air |  |
| 20 | 129.048 | 0.96 | 1.80518 / 25.4 | element 11 |
| 21 | 22.365 | 5.57 | 1.51633 / 64.1 | element 12 |
| 22 | -31.991 | 2.9 | air |  |
| 23 | -66.858 | 2.35 | 1.6398 / 34.5 | element 13 |
| 24 | -36.275 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.5 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 56.7 | mm | 0.227 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.5 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 62.15 | mm | 0.249 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.5 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 70.35 | mm | 0.281 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
