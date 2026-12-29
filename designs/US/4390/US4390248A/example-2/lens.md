# Zoom lens, 16 elements, 36.2 to 102 mm, f/3.5

- lens: US4390248A/example-2
- source: US4390248A
- example: Example 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 102
- f_number: 3.5
- half_field_deg: 30.85 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide angle zoom lens". It has 16 elements
with spherical surfaces only. The focal length is 36.2 to 102 mm at f/3.5, with a half field of
30.85 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 19. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d18 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 36.2 | 3.5 | 30.85 | 0.996 | 16.53 | 10.2 | 57.50256 |
| 2 | 70 | 3.5 | not given | 16.603 | 2.926 | 8.197 | 57.523758 |
| 3 | 102 | 3.5 | 12 | 23.012 | 2.841 | 1.873 | 57.536503 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108 | 2.8 | 1.80518 / 25.4 | element 1 |
| 2 | 46.403 | 7.23 | 1.6583 / 57.3 | element 2 |
| 3 | 147.55 | 0.1 | air |  |
| 4 | 73.34 | 3.79 | 1.6968 / 55.5 | element 3 |
| 5 | 144.346 | 0.1 | air |  |
| 6 | 47.137 | 6.63 | 1.6968 / 55.5 | element 4 |
| 7 | 185.394 | d7 | air |  |
| 8 | 213.199 | 1.6 | 1.841 / 43.2 | element 5 |
| 9 | 24.125 | 1.66 | air |  |
| 10 | 40.167 | 1.5 | 1.816 / 46.6 | element 6 |
| 11 | 18.858 | 4.99 | air |  |
| 12 | -200.536 | 1.3 | 1.6968 / 55.5 | element 7 |
| 13 | 43.208 | 0.46 | air |  |
| 14 | 28.244 | 3.71 | 1.84666 / 23.9 | element 8 |
| 15 | infinity | d15 | air |  |
| 16 | -37.304 | 0.7 | 1.6968 / 55.5 | element 9 |
| 17 | infinity | 1.8 | 1.70154 / 41.1 | element 10 |
| 18 | -116.625 | d18 | air |  |
| 19 | 64.379 | 4.27 | 1.6968 / 55.5 | element 11 |
| 20 | -64.72 | 0.1 | air |  |
| 21 | 28.44 | 4.52 | 1.54041 / 51 | element 12 |
| 22 | -35.429 | 1.2 | 1.804 / 46.6 | element 13 |
| 23 | 9327.53 | 6.15 | air |  |
| 24 | -211.726 | 2.39 | 1.84666 / 23.9 | element 14 |
| 25 | 32.627 | 2.3 | air |  |
| 26 | -115.863 | 3.03 | 1.60311 / 60.7 | element 15 |
| 27 | -28.236 | 0.91 | air |  |
| 28 | 44.178 | 3.3 | 1.60311 / 60.7 | element 16 |
| 29 | 569.706 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is in front of the relay lens (the fourth component) and moves when
  the lens zooms, without distances.
