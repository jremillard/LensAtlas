# Zoom lens, 13 elements, 100 to 283 mm, f/4

- lens: US4509833A/example-4
- source: US4509833A
- example: Example 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 283
- f_number: 4
- half_field_deg: 36.8 to 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "High variable magnification wide angle zoom
lens". It has 13 elements with spherical surfaces only. The focal length is 100 to 283 mm at f/4,
with a half field of 36.8 to 14.7 degrees. The table gives 3 positions.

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
| 1 | 100 | 4 | 36.8 | 145.36 | 4.27 | 126.2411 |
| 2 | 193 | 4 | not given | 38.63 | 26.62 | 169.670948 |
| 3 | 283 | 4 | 14.7 | 2.1 | 47.26 | 209.730338 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 480.45 | 15.54 | 1.60311 / 60.7 | element 1 |
| 2 | -21581.57 | 0.52 | air |  |
| 3 | 253.22 | 6.66 | 1.804 / 46.6 | element 2 |
| 4 | 74.93 | 30.55 | air |  |
| 5 | 1103.65 | 16.09 | 1.63636 / 35.4 | element 3 |
| 6 | -208.16 | 2.71 | air |  |
| 7 | -187.17 | 4.86 | 1.816 / 46.6 | element 4 |
| 8 | 321.93 | 4.22 | air |  |
| 9 | 124.26 | 10.65 | 1.80518 / 25.4 | element 5 |
| 10 | 231.35 | d10 | air |  |
| 11 | 142.52 | 11.91 | 1.7725 / 49.6 | element 6 |
| 12 | 1221.67 | 7.66 | air |  |
| 13 | 95.82 | 13.61 | 1.713 / 53.8 | element 7 |
| 14 | 283.63 | 0.45 | air |  |
| 15 | 87.86 | 11.14 | 1.60311 / 60.7 | element 8 |
| 16 | 184.29 | 5 | air |  |
| 17 | 4053.4 | 10.03 | 1.84666 / 23.9 | element 9 |
| 18 | 59.61 | 10 | air |  |
| 19 | 272.84 | 11.23 | 1.7495 / 35.3 | element 10 |
| 20 | -158.61 | d20 | air |  |
| 21 | -352.02 | 10.31 | 1.60342 / 38 | element 11 |
| 22 | -178.75 | 6.24 | 1.79952 / 42.2 | element 12 |
| 23 | 230.96 | 4.28 | air |  |
| 24 | 269.81 | 8.64 | 1.6398 / 34.5 | element 13 |
| 25 | -295.4 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 193 | mm | 0.772 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 283 | mm | 1.13 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says only that it is in the second lens group.
