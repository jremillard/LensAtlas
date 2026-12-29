# Zoom lens, 12 elements, 70.13 to 207.58 mm, f/4

- lens: US4380377A/example-3
- source: US4380377A
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 70.13 to 207.58
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 12 elements with
spherical surfaces only. The focal length is 70.13 to 207.58 mm at f/4. The table gives 3 positions.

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
| 1 | 70.13 | 4 | not given | 1.06 | 39.07 | 13.44 | 42.398959 |
| 2 | 120.82 | 4 | not given | 25.69 | 24.84 | 3.05 | 42.385707 |
| 3 | 207.58 | 4 | not given | 39.93 | 0.46 | 13.18 | 42.396124 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 173.058 | 2.8 | 1.80518 / 25.4 | element 1 |
| 2 | 72.287 | 6.6 | 1.61272 / 58.7 | element 2 |
| 3 | -519.949 | 0.2 | air |  |
| 4 | 85.883 | 4.7 | 1.61272 / 58.7 | element 3 |
| 5 | 1980.009 | d5 | air |  |
| 6 | 469.026 | 1.5 | 1.713 / 53.9 | element 4 |
| 7 | 40.848 | 4.2 | air |  |
| 8 | -46.589 | 1.5 | 1.713 / 53.9 | element 5 |
| 9 | 43.733 | 3.4 | 1.84666 / 23.9 | element 6 |
| 10 | 1809.546 | d10 | air |  |
| 11 | 70.413 | 1.5 | 1.80518 / 25.4 | element 7 |
| 12 | 37.97 | 5.8 | 1.55963 / 61.2 | element 8 |
| 13 | -108.476 | d13 | air |  |
| 14 | 37.23 | 4.5 | 1.6425 / 58.4 | element 9 |
| 15 | 235.372 | 7.3 | air |  |
| 16 | -213.357 | 2 | 1.80518 / 25.4 | element 10 |
| 17 | 625.449 | 44.75 | air |  |
| 18 | -20.642 | 2 | 1.8061 / 40.9 | element 11 |
| 19 | -33.727 | 0.3 | air |  |
| 20 | 105.767 | 3.5 | 1.59551 / 39.2 | element 12 |
| 21 | -154.221 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70.13 | mm | 0.281 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 120.82 | mm | 0.483 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 207.58 | mm | 0.83 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
