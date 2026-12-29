# Zoom lens, 8 elements, 100 to 173.85 mm, f/3.5

- lens: US4370031A/example-1
- source: US4370031A
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 173.85
- f_number: 3.5
- half_field_deg: 29 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom objective of small size". It has 8
elements with spherical surfaces only. The focal length is 100 to 173.85 mm at f/3.5, with a half
field of 29 to 17.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 100 | 3.5 | 29 | 89.98 | 103.921298 |
| 2 | 141 | 3.5 | not given | 29.44 | 125.824744 |
| 3 | 173.85 | 3.5 | 17.7 | 1.58 | 143.348687 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.447 | 5.13 | 1.72342 / 38 | element 1 |
| 2 | 59.204 | 24.44 | air |  |
| 3 | -275.618 | 4.36 | 1.51633 / 64.1 | element 2 |
| 4 | 258.402 | 1.92 | air |  |
| 5 | 92.544 | 8.72 | 1.7552 / 27.5 | element 3 |
| 6 | 176.241 | d6 | air |  |
| 7 | 127.664 | 7.07 | 1.6968 / 55.5 | element 4 |
| 8 | -1858.91 | 0.26 | air |  |
| 9 | 61.033 | 8.45 | 1.6968 / 55.5 | element 5 |
| 10 | 189.998 | 5.9 | air |  |
| 11 | 74.301 | 8.13 | 1.60311 / 60.7 | element 6 |
| 12 | 115.788 | 2.55 | air |  |
| 13 | 1619.31 | 6.71 | 1.80518 / 25.4 | element 7 |
| 14 | 43.638 | 15.98 | air |  |
| 15 | 269.518 | 7.07 | 1.63636 / 35.4 | element 8 |
| 16 | -122.982 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 141 | mm | 0.564 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 173.85 | mm | 0.695 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
