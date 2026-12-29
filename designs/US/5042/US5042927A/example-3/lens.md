# Zoom lens, 11 elements, 82.8 to 193.09 mm

- lens: US5042927A/example-3
- source: US5042927A
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.8 to 193.09
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 11 elements with
spherical surfaces only. The focal length is 82.8 to 193.09 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d12 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 82.8 | not given | not given | 3.56 | 21.02 | 0.54 | 20.44 | 40.093377 |
| 2 | 135.34 | not given | not given | 37.5 | 9.55 | 14.02 | 10.7 | 41.424761 |
| 3 | 193.09 | not given | not given | 51.31 | 3.07 | 12.47 | 0.8 | 60.061494 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.48 | 1.8 | 1.80518 / 25.4 | element 1 |
| 2 | 39.05 | 0.46 | air |  |
| 3 | 41.07 | 5 | 1.60311 / 60.7 | element 2 |
| 4 | -2567.77 | d4 | air |  |
| 5 | -43.61 | 1 | 1.7859 / 44.2 | element 3 |
| 6 | 35.57 | 2.5 | 1.80518 / 25.4 | element 4 |
| 7 | -3509.73 | d7 | air |  |
| 8 | 286.71 | 1.2 | 1.84666 / 23.9 | element 5 |
| 9 | 46.34 | 2.5 | 1.60311 / 60.7 | element 6 |
| 10 | 574.49 | 0.7 | air |  |
| 11 | -145.33 | 3 | 1.55333 / 46.2 | element 7 |
| 12 | -30.25 | d12 | air |  |
| 13 | 32.53 | 3.6 | 1.52325 / 58.5 | element 8 |
| 14 | -89.84 | 0.67 | air |  |
| 15 | -49.02 | 1.2 | 1.80518 / 25.4 | element 9 |
| 16 | -81.73 | d16 | air |  |
| 17 | -204.86 | 2.8 | 1.84666 / 23.9 | element 10 |
| 18 | -30.48 | 1 | air |  |
| 19 | -28.03 | 1 | 1.8061 / 40.9 | element 11 |
| 20 | 40.26 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.8 | mm | 0.331 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 135.34 | mm | 0.541 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 193.09 | mm | 0.772 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
