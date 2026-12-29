# Camera lens, 13 elements, 36 mm, f/3.5

- lens: US4348082A/example-1
- source: US4348082A
- example: Example 1, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: 3.5
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogalu Kogyo Kabushiki Kaisha from the patent "Zoom lens having high zoom
ratio including wide angle range". It has 13 elements with spherical surfaces only. The focal length
is 36 mm at f/3.5, with a half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.075 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 47.054 | 11 | 1.64 / 60.1 | element 2 |
| 3 | -395.19 | 0.22 | air |  |
| 4 | 61.818 | 4.67 | 1.64 / 60.1 | element 3 |
| 5 | 182.624 | 1.57 | air |  |
| 6 | 104.352 | 1.45 | 1.883 / 40.8 | element 4 |
| 7 | 26.817 | 4.97 | air |  |
| 8 | -49.373 | 1.39 | 1.6968 / 56.5 | element 5 |
| 9 | 20.728 | 2.03 | air |  |
| 10 | 25.443 | 3 | 1.84666 / 23.9 | element 6 |
| 11 | 97.28 | 25.88 | air |  |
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
| 24 | -36.275 | 56.694559 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
