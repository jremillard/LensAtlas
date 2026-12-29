# Zoom lens, 7 elements, 61.55 to 175.17 mm, f/4.3 to 4.6

- lens: US6226122B1/example-1
- source: US6226122B1
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 61.55 to 175.17
- f_number: 4.3 to 4.6
- half_field_deg: 6.5 to 2.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Observation optical system and optical
apparatus having the same". It has 7 elements with spherical surfaces only. The focal length is
61.55 to 175.17 mm at f/4.3 to 4.6, with a half field of 6.5 to 2.3 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d6 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 61.55 | 4.3 | 6.5 | 25.38 | 65.47 | 10.67 | 11.358708 |
| 2 | 107.33 | not given | not given | 50.92 | 30.56 | 20.03 | 11.364395 |
| 3 | 175.17 | 4.6 | 2.3 | 76.47 | 1.62 | 23.42 | 11.365723 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.526 | 5.98 | 1.51633 / 64.2 | element 1 |
| 2 | -78.491 | 1.9 | 1.60342 / 38 | element 2 |
| 3 | -348.351 | d3 | air |  |
| 4 | -89.765 | 1.2 | 1.72342 / 38 | element 3 |
| 5 | 23.994 | 4.43 | 1.84666 / 23.8 | element 4 |
| 6 | 60.816 | d6 | air |  |
| 7 | 54.304 | 4.05 | 1.72342 / 38 | element 5 |
| 8 | -214.784 | 3.48 | air |  |
| 9 | 28.962 | 2 | 1.84666 / 23.8 | element 6 |
| 10 | 17.74 | 5.69 | 1.48749 / 70.2 | element 7 |
| 11 | 48.67 | d11 | air |  |
| 12 | infinity | 80 | 1.56833 / 56.1 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 61.55 | mm | 0.246 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 107.33 | mm | 0.429 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 175.17 | mm | 0.701 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
