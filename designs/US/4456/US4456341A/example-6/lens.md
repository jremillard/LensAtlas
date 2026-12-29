# Zoom lens, 13 elements, 71 to 149.16 mm, f/4

- lens: US4456341A/example-6
- source: US4456341A
- example: Example 6, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71 to 149.16
- f_number: 4
- half_field_deg: 17.2 to 8.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom objective". It has 13 elements with
spherical surfaces only. The focal length is 71 to 149.16 mm at f/4, with a half field of 17.2 to
8.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 71 | 4 | 17.2 | 3.3 | 24.92 | 11.27 | 36.797067 |
| 2 | 106.56 | 4 | not given | 22.5 | 13.89 | 3.09 | 36.807603 |
| 3 | 149.16 | 4 | 8.05 | 33.62 | 0.49 | 5.36 | 36.813034 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.38 | 2.4 | 1.80518 / 25.4 | element 1 |
| 2 | 64.11 | 6.33 | 1.60311 / 60.7 | element 2 |
| 3 | -3415.78 | 0.15 | air |  |
| 4 | 95.36 | 3.5 | 1.51633 / 64.1 | element 3 |
| 5 | -1433.03 | d5 | air |  |
| 6 | -169.29 | 3.3 | 1.84666 / 23.9 | element 4 |
| 7 | -45.63 | 1.5 | 1.51633 / 64.1 | element 5 |
| 8 | 47.12 | 3.15 | air |  |
| 9 | -41.79 | 1.5 | 1.6425 / 58.4 | element 6 |
| 10 | 215.27 | d10 | air |  |
| 11 | 150.99 | 5.1 | 1.50137 / 56.4 | element 7 |
| 12 | -27.02 | 1.5 | 1.80518 / 25.4 | element 8 |
| 13 | -43.37 | d13 | air |  |
| 14 | 30.67 | 3.5 | 1.49831 / 65 | element 9 |
| 15 | 69.77 | 0.15 | air |  |
| 16 | 36.01 | 2.3 | 1.49831 / 65 | element 10 |
| 17 | 101.37 | 0.71 | air |  |
| 18 | 194.08 | 1.6 | 1.80518 / 25.4 | element 11 |
| 19 | 86.63 | 37.85 | air |  |
| 20 | -16.97 | 1.6 | 1.66672 / 48.3 | element 12 |
| 21 | -27.9 | 0.15 | air |  |
| 22 | 64.08 | 3.3 | 1.59551 / 39.2 | element 13 |
| 23 | 834.12 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71 | mm | 0.284 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 106.56 | mm | 0.426 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 149.16 | mm | 0.597 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
