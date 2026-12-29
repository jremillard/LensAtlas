# Zoom lens, 15 elements, 1 to 19.6 mm, f/1.85 to 3.59

- lens: US5847882A/example-2
- source: US5847882A
- example: Example 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 19.6
- f_number: 1.85 to 3.59
- half_field_deg: 33.8 to 1.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focusing zoom lens". It has 15 elements
with spherical surfaces only. The focal length is 1 to 19.6 mm at f/1.85 to 3.59, with a half field
of 33.8 to 1.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d15 | d23 | d25 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 33.8 | 0.25 | 5.53 | 1.73 | 0.32 | 2.73 | 1.175465 |
| 2 | 8.18 | not given | not given | 4.27 | 1.5 | 0.66 | 2.85 | 1.26 | 1.200839 |
| 3 | 19.6 | 3.59 | 1.95 | 5.41 | 0.37 | 0.36 | 2.09 | 2.32 | 1.196922 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.8 | 0.33 | 1.846659 / 23.8 | element 1 |
| 2 | 6.548 | 0.24 | air |  |
| 3 | 8.744 | 0.93 | 1.603112 / 60.7 | element 2 |
| 4 | -91.307 | 0.05 | air |  |
| 5 | 5.318 | 1.05 | 1.603112 / 60.7 | element 3 |
| 6 | 89.506 | d6 | air |  |
| 7 | 68.327 | 0.16 | 1.882997 / 40.8 | element 4 |
| 8 | 1.718 | 0.51 | air |  |
| 9 | -4.669 | 0.16 | 1.834807 / 42.7 | element 5 |
| 10 | 2.903 | 0.27 | air |  |
| 11 | 3.294 | 0.61 | 1.846659 / 23.8 | element 6 |
| 12 | -6.563 | 0.02 | air |  |
| 13 | -11.877 | 0.16 | 1.772499 / 49.6 | element 7 |
| 14 | 9.429 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 8.067 | 0.8 | 1.603112 / 60.7 | element 8 |
| 17 | -5.091 | 0.05 | air |  |
| 18 | 3.527 | 0.82 | 1.603112 / 60.7 | element 9 |
| 19 | -12.033 | 0.09 | air |  |
| 20 | -6.103 | 0.27 | 1.834 / 37.2 | element 10 |
| 21 | 2.842 | 0.05 | air |  |
| 22 | 3.131 | 0.72 | 1.603112 / 60.7 | element 11 |
| 23 | -5.316 | d23 | air |  |
| 24 | -5.373 | 0.19 | 1.772499 / 49.6 | element 12 |
| 25 | 5.527 | d25 | air |  |
| 26 | 8.977 | 0.82 | 1.603112 / 60.7 | element 13 |
| 27 | -4.983 | 0.05 | air |  |
| 28 | 3.004 | 0.19 | 1.846659 / 23.8 | element 14 |
| 29 | 2.084 | 0.1 | air |  |
| 30 | 2.367 | 0.9 | 1.51633 / 64.2 | element 15 |
| 31 | 559.466 | 0.55 | air |  |
| 32 | infinity | 1.19 | 1.51633 / 64.2 |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 8.18 | mm | 0.0327 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 19.6 | mm | 0.0784 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
