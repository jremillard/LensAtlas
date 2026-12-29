# Zoom lens, 12 elements, 70.55 to 205.31 mm, f/4

- lens: US4380377A/example-1
- source: US4380377A
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 70.55 to 205.31
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 12 elements with
spherical surfaces only. The focal length is 70.55 to 205.31 mm at f/4. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 70.55 | 4 | not given | 0.5 | 34.12 | 18.62 | 42.685467 |
| 2 | 137.04 | 4 | not given | 32.54 | 17.63 | 3.07 | 42.675778 |
| 3 | 205.31 | 4 | not given | 43.86 | 0.68 | 8.7 | 42.662497 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.296 | 2.8 | 1.80518 / 25.4 | element 1 |
| 2 | 67.895 | 6.6 | 1.61272 / 58.7 | element 2 |
| 3 | -4571.825 | 0.2 | air |  |
| 4 | 94.482 | 4.7 | 1.61272 / 58.7 | element 3 |
| 5 | 26667.449 | d5 | air |  |
| 6 | 464.312 | 1.5 | 1.713 / 53.9 | element 4 |
| 7 | 40.285 | 4.2 | air |  |
| 8 | -45.202 | 1.5 | 1.713 / 53.9 | element 5 |
| 9 | 44.784 | 3.4 | 1.84666 / 23 | element 6 |
| 10 | -3270.421 | d10 | air |  |
| 11 | 108.4 | 5.8 | 1.51633 / 64.1 | element 7 |
| 12 | -32.441 | 1.5 | 1.7552 / 27.5 | element 8 |
| 13 | -56.83 | d13 | air |  |
| 14 | 36.187 | 4.5 | 1.61272 / 58.7 | element 9 |
| 15 | 797.679 | 1.95 | air |  |
| 16 | -213.357 | 2 | 1.80518 / 25.4 | element 10 |
| 17 | 570.712 | 47.33 | air |  |
| 18 | -19.993 | 2 | 1.8061 / 40.9 | element 11 |
| 19 | -42.359 | 0.3 | air |  |
| 20 | 172.917 | 3.5 | 1.59551 / 39.2 | element 12 |
| 21 | -61.717 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70.55 | mm | 0.282 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 137.04 | mm | 0.548 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 205.31 | mm | 0.821 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
