# Zoom lens, 15 elements, 1 to 19.89 mm, f/1.85 to 3.59

- lens: US5847882A/example-6
- source: US5847882A
- example: Example 6, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 19.89
- f_number: 1.85 to 3.59
- half_field_deg: 31.45 to 1.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focusing zoom lens". It has 15 elements
with spherical surfaces only. The focal length is 1 to 19.89 mm at f/1.85 to 3.59, with a half field
of 31.45 to 1.75 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d21 | d24 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 31.45 | 0.22 | 6.54 | 0.5 | 2.56 | 1.300593 |
| 2 | 7.75 | not given | not given | 5.05 | 1.72 | 2.41 | 0.64 | 1.320869 |
| 3 | 19.89 | 3.59 | 1.75 | 6.41 | 0.36 | 0.84 | 2.22 | 1.298344 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.431 | 0.3 | 1.846659 / 23.8 | element 1 |
| 2 | 5.526 | 0.47 | air |  |
| 3 | 11.054 | 0.67 | 1.603112 / 60.7 | element 2 |
| 4 | 73.823 | 0.05 | air |  |
| 5 | 5.258 | 1.25 | 1.603112 / 60.7 | element 3 |
| 6 | -53.851 | d6 | air |  |
| 7 | 313.377 | 0.15 | 1.882997 / 40.8 | element 4 |
| 8 | 1.345 | 0.51 | air |  |
| 9 | -3.226 | 0.15 | 1.834807 / 42.7 | element 5 |
| 10 | 8.593 | 0.15 | air |  |
| 11 | 3.561 | 0.62 | 1.846659 / 23.8 | element 6 |
| 12 | -5.519 | 0.17 | air |  |
| 13 | -21.441 | 0.17 | 1.834807 / 42.7 | element 7 |
| 14 | 11.42 | d14 | air |  |
| 15 | infinity | 0.35 | air | stop |
| 16 | 12.921 | 0.89 | 1.51633 / 64.2 | element 8 |
| 17 | -3.641 | 0.04 | air |  |
| 18 | 4.127 | 0.85 | 1.603112 / 60.7 | element 9 |
| 19 | -4.391 | 0.03 | air |  |
| 20 | -3.946 | 0.2 | 1.846659 / 23.8 | element 10 |
| 21 | -16.696 | d21 | air |  |
| 22 | -6 | 0.5 | 1.805177 / 25.4 | element 11 |
| 23 | -2.018 | 0.11 | 1.834807 / 42.7 | element 12 |
| 24 | 8.444 | d24 | air |  |
| 25 | 8.24 | 0.75 | 1.603112 / 60.7 | element 13 |
| 26 | -4.299 | 0.05 | air |  |
| 27 | 3.551 | 0.17 | 1.846659 / 23.8 | element 14 |
| 28 | 1.825 | 0.08 | air |  |
| 29 | 2.072 | 0.75 | 1.603112 / 60.7 | element 15 |
| 30 | 19.436 | 0.5 | air |  |
| 31 | infinity | 1.08 | 1.51633 / 64.2 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 7.75 | mm | 0.031 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 19.89 | mm | 0.0796 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
