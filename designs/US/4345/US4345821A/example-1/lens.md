# Zoom lens, 18 elements, 186 to 390 mm, f/4.5

- lens: US4345821A/example-1
- source: US4345821A
- example: Example 1, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 186 to 390
- f_number: 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens". It has 18 elements
with spherical surfaces only. The focal length is 186 to 390 mm at f/4.5. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d20 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 186 | 4.5 | not given | 1.85 | 76.02 | 8.39 | 46.875627 |
| 2 | 270 | 4.5 | not given | 34.37 | 37.98 | 13.91 | 46.997307 |
| 3 | 390 | 4.5 | not given | 67.16 | 1.94 | 17.17 | 46.855885 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 216.203 | 11 | 1.48749 / 70.1 | element 1 |
| 2 | -368.288 | 0.1 | air |  |
| 3 | 210 | 11.55 | 1.48749 / 70.1 | element 2 |
| 4 | -300 | 1.05 | air |  |
| 5 | -289.67 | 8.22 | 1.7725 / 49.6 | element 3 |
| 6 | 159.718 | 9.5 | 1.48749 / 70.1 | element 4 |
| 7 | infinity | d7 | air |  |
| 8 | 2539.34 | 6.5 | 1.618 / 63.4 | element 5 |
| 9 | 140.152 | 9.24 | air |  |
| 10 | -102 | 9.76 | 1.80518 / 25.4 | element 6 |
| 11 | -62.234 | 2.89 | 1.618 / 63.4 | element 7 |
| 12 | 636.576 | d12 | air |  |
| 13 | 400 | 7.09 | 1.618 / 63.4 | element 8 |
| 14 | -117 | 0.1 | air |  |
| 15 | 89.24 | 11.82 | 1.64328 / 47.9 | element 9 |
| 16 | -89.24 | 2.99 | 1.74077 / 27.8 | element 10 |
| 17 | -2221.231 | 0.1 | air |  |
| 18 | 54 | 8.25 | 1.618 / 63.4 | element 11 |
| 19 | 921.767 | 2.68 | 1.68893 / 31.1 | element 12 |
| 20 | 48.8 | d20 | air |  |
| 21 | -155 | 2.49 | 1.816 / 46.6 | element 13 |
| 22 | 89.373 | 0.1 | air |  |
| 23 | 39.688 | 6.06 | 1.61293 / 37 | element 14 |
| 24 | 199.61 | 16.27 | air |  |
| 25 | 189.738 | 2.22 | 1.83481 / 42.7 | element 15 |
| 26 | 29.702 | 1.26 | air |  |
| 27 | 34.227 | 4.27 | 1.6727 / 32.1 | element 16 |
| 28 | 328.301 | 71.17 | air |  |
| 29 | -46.966 | 3.4 | 1.83481 / 42.7 | element 17 |
| 30 | -85 | 2.38 | air |  |
| 31 | 75.123 | 4.5 | 1.61293 / 37 | element 18 |
| 32 | 317.405 | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 186 | mm | 0.744 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 270 | mm | 1.08 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 390 | mm | 1.56 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
