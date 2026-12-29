# Zoom lens, 8 elements, 1 to 2.7 mm, f/3.5 to 4.5

- lens: US4190323A/example-4
- source: US4190323A
- example: Example 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.7
- f_number: 3.5 to 4.5
- half_field_deg: 38.1 to 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide angle zoom lens with high
zoom ratio". It has 8 elements with spherical surfaces only. The focal length is 1 to 2.7 mm at
f/3.5 to 4.5, with a half field of 38.1 to 15.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 8, at the distance s8 in the table, as printed in the patent.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | s8 | d16 |
|---|---|---|---|---|---|---|
| 1 | 1 | 3.5 | 38.1 | 1.7301 | 1.6853 | 1.551749 |
| 2 | 1.77 | not given | not given | 0.6192 | 0.5744 | 2.178858 |
| 3 | 2.7 | 4.5 | 15.5 | 0.1249 | 0.0801 | 2.932223 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.5257 | 0.1319 | 1.618 / 63.4 | element 1 |
| 2 | -9.3309 | 0.0035 | air |  |
| 3 | 5.2263 | 0.0416 | 1.83481 / 42.7 | element 2 |
| 4 | 0.8187 | 0.2979 | air |  |
| 5 | 17.4902 | 0.0486 | 1.841 / 43.2 | element 3 |
| 6 | 1.9875 | 0.0755 | air |  |
| 7 | 1.3272 | 0.1492 | 1.80518 / 25.4 | element 4 |
| 8 | 5.9227 | d8 | air |  |
| 9 | 1.3969 | 0.2376 | 1.804 / 46.6 | element 5 |
| 10 | 108.5188 | 0.0035 | air |  |
| 11 | 0.7779 | 0.1249 | 1.67 / 57.4 | element 6 |
| 12 | 1.8514 | 0.0881 | air |  |
| 13 | 35.2537 | 0.2528 | 1.84666 / 23.9 | element 7 |
| 14 | 0.6369 | 0.0867 | air |  |
| 15 | 1.6809 | 0.1145 | 1.59551 / 39.2 | element 8 |
| 16 | -1.6579 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 1.77 | mm | 0.00708 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 2.7 | mm | 0.05 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- A second, fixed diaphragm behind the last surface.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
