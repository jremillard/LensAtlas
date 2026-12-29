# Zoom lens, 10 elements, 6.2 to 18 mm, f/2 to 2.8

- lens: US5543969A/embodiment-4
- source: US5543969A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.2 to 18
- f_number: 2 to 2.8
- half_field_deg: 26.4 to 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 10
elements with spherical surfaces only. The focal length is 6.2 to 18 mm at f/2 to 2.8, with a half
field of 26.4 to 9.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 6.2 | 2 | 26.4 | 3.2 | 23.88 | 1 | 0.000054 |
| 2 | 12 | 2.4 | 13.9 | 12.39 | 10.72 | 4.97 | 0.003625 |
| 3 | 18 | 2.8 | 9.4 | 14.45 | 4.06 | 9.57 | 0.002689 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.068 | 1.4 | 1.80518 / 25.4 | element 1 |
| 2 | 19.874 | 0.59 | air |  |
| 3 | 25.14 | 3.78 | 1.58267 / 46.4 | element 2 |
| 4 | -107.221 | d4 | air |  |
| 5 | 60.319 | 1 | 1.83481 / 42.7 | element 3 |
| 6 | 6.573 | 2.71 | air |  |
| 7 | -16.257 | 1 | 1.804 / 46.6 | element 4 |
| 8 | 45.243 | 0.1 | air |  |
| 9 | 16.256 | 2.9 | 1.84666 / 23.8 | element 5 |
| 10 | -41.887 | d10 | air |  |
| 11 | -388.257 | 3.9 | 1.7495 / 35.3 | element 6 |
| 12 | -25.427 | 0.1 | air |  |
| 13 | 16.085 | 2.54 | 1.7725 / 49.6 | element 7 |
| 14 | -74.583 | 0.32 | air |  |
| 15 | -28.012 | 1.1 | 1.84666 / 23.8 | element 8 |
| 16 | 28.012 | 3.31 | air |  |
| 17 | 25.756 | 1.2 | 1.80518 / 25.4 | element 9 |
| 18 | 13.011 | 0.34 | air |  |
| 19 | 19.623 | 2.63 | 1.7725 / 49.6 | element 10 |
| 20 | -19.623 | d20 | air |  |
| 21 | infinity | 23 | 1.49782 / 66.8 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.2 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 18 | mm | 0.072 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
