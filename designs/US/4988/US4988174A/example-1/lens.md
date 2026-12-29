# Zoom lens, 14 elements, 1 to 7.6 mm, f/1.2 to 1.8

- lens: US4988174A/example-1
- source: US4988174A
- example: Example 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.6
- f_number: 1.2 to 1.8
- half_field_deg: 25.4 to 3.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 1 to 7.6 mm at f/1.2 to 1.8, with a half field of 25.4 to 3.55
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.2 | 25.4 | 0.16 | 3.25 | 0.37 | 0.363503 |
| 2 | 2.7 | not given | not given | 2.1 | 0.78 | 0.9 | 0.360902 |
| 3 | 7.6 | 1.8 | 3.55 | 3.21 | 0.45 | 0.12 | 0.362381 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.1 | 0.21 | 1.80518 / 25.4 | element 1 |
| 2 | 4.869 | 0.79 | 1.60311 / 60.7 | element 2 |
| 3 | -11.992 | 0.02 | air |  |
| 4 | 3.964 | 0.45 | 1.6968 / 55.5 | element 3 |
| 5 | 10.483 | d5 | air |  |
| 6 | 20.812 | 0.11 | 1.7725 / 49.6 | element 4 |
| 7 | 1.637 | 0.44 | air |  |
| 8 | -2.01 | 0.1 | 1.6968 / 55.5 | element 5 |
| 9 | 2.01 | 0.29 | 1.84666 / 23.9 | element 6 |
| 10 | -61.022 | d10 | air |  |
| 11 | -3.437 | 0.12 | 1.6968 / 55.5 | element 7 |
| 12 | -30.932 | d12 | air |  |
| 13 | 14.757 | 0.51 | 1.60311 / 60.7 | element 8 |
| 14 | -2.751 | 0.11 | air |  |
| 15 | infinity | 0.22 | air | stop |
| 16 | 3.135 | 0.58 | 1.63854 / 55.4 | element 9 |
| 17 | -6.674 | 0.18 | air |  |
| 18 | -2.863 | 0.15 | 1.80518 / 25.4 | element 10 |
| 19 | 21.463 | 0.02 | air |  |
| 20 | 2.267 | 0.59 | 1.65844 / 50.9 | element 11 |
| 21 | -20.198 | 1.09 | air |  |
| 22 | 86.919 | 0.09 | 1.834 / 37.2 | element 12 |
| 23 | 1.367 | 0.15 | air |  |
| 24 | 4.744 | 0.3 | 1.51633 / 64.1 | element 13 |
| 25 | -2.775 | 0.02 | air |  |
| 26 | 1.553 | 0.38 | 1.62299 / 58.2 | element 14 |
| 27 | 48.438 | 0.56 | air |  |
| 28 | infinity | 0.67 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 2.7 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 7.6 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
