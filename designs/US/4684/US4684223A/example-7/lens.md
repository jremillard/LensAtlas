# Zoom lens, 13 elements, 29 to 82.2 mm, f/4

- lens: US4684223A/example-7
- source: US4684223A
- example: Example 7, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 82.2
- f_number: 4
- half_field_deg: 36.8 to 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of the rear focusing type". It has
13 elements with spherical surfaces only. The focal length is 29 to 82.2 mm at f/4, with a half
field of 36.8 to 14.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d10 | d20 | d25 |
|---|---|---|---|---|---|---|
| 1 | 29 | 4 | 36.8 | 41.82 | 1.477 | 35.849895 |
| 2 | 56 | 4 | not given | 11.321 | 5.397 | 51.539246 |
| 3 | 82.2 | 4 | 14.7 | 0.733 | 9.077 | 66.270356 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 143.815 | 4.41 | 1.60311 / 60.7 | element 1 |
| 2 | -11075.152 | 0.15 | air |  |
| 3 | 72.431 | 1.93 | 1.804 / 46.6 | element 2 |
| 4 | 21.799 | 8.86 | air |  |
| 5 | 280.713 | 4.54 | 1.63636 / 35.4 | element 3 |
| 6 | -60.457 | 1.01 | air |  |
| 7 | -54.113 | 1.41 | 1.816 / 46.6 | element 4 |
| 8 | 91.691 | 1.2 | air |  |
| 9 | 36.069 | 2.91 | 1.80518 / 25.4 | element 5 |
| 10 | 66.749 | d10 | air |  |
| 11 | 40.052 | 3.8 | 1.7725 / 49.6 | element 6 |
| 12 | 341.176 | 2.15 | air |  |
| 13 | 26.915 | 3.61 | 1.713 / 53.8 | element 7 |
| 14 | 79.675 | 0.13 | air |  |
| 15 | 24.767 | 3.23 | 1.60311 / 60.7 | element 8 |
| 16 | 51.513 | 1.41 | air |  |
| 17 | 780.489 | 2.54 | 1.84666 / 23.9 | element 9 |
| 18 | 16.954 | 3 | air |  |
| 19 | 79.773 | 3.29 | 1.7495 / 35.3 | element 10 |
| 20 | -44.533 | d20 | air |  |
| 21 | -148.919 | 1.9 | 1.60342 / 38 | element 11 |
| 22 | -37.656 | 1.48 | 1.79952 / 42.2 | element 12 |
| 23 | 57.978 | 2.25 | air |  |
| 24 | 63.772 | 2.56 | 1.6398 / 34.5 | element 13 |
| 25 | -116.395 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 56 | mm | 0.224 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 82.2 | mm | 0.329 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
