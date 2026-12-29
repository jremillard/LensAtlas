# Zoom lens, 7 elements, 40 to 60 mm, f/4.5 to 5.6

- lens: US4659186A/example-2
- source: US4659186A
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40 to 60
- f_number: 4.5 to 5.6
- half_field_deg: 28.4 to 19.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Small size zoom lens". It has 7 elements with
spherical surfaces only. The focal length is 40 to 60 mm at f/4.5 to 5.6, with a half field of 28.4
to 19.85 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 40 | 4.5 | 28.4 | 26.42 | 5.006985 |
| 2 | 50 | not given | not given | 19.01 | 19.510011 |
| 3 | 60 | 5.6 | 19.85 | 14.07 | 34.013144 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.86 | 1.54 | 1.7725 / 49.6 | element 1 |
| 2 | 60.85 | 1.3 | air |  |
| 3 | -17.48 | 2.44 | 1.79952 / 42.2 | element 2 |
| 4 | 47.49 | 0.4 | air |  |
| 5 | 201.94 | 3.51 | 1.7725 / 49.6 | element 3 |
| 6 | -23.9 | 0.15 | air |  |
| 7 | 265.24 | 1 | 1.6727 / 32.1 | element 4 |
| 8 | 36.32 | 3.4 | 1.60311 / 60.7 | element 5 |
| 9 | -20.66 | d9 | air |  |
| 10 | -23.17 | 1 | 1.6516 / 58.6 | element 6 |
| 11 | 249.48 | 1.05 | air |  |
| 12 | -148.32 | 4.5 | 1.717 / 47.9 | element 7 |
| 13 | -57.4 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
