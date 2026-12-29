# Zoom lens, 13 elements, 100 to 283 mm, f/4

- lens: US4509833A/example-1
- source: US4509833A
- example: Example 1, in text.md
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
| 1 | 100 | 4 | 36.8 | 145.27 | 4.04 | 126.919992 |
| 2 | 193 | 4 | not given | 38.93 | 26.25 | 170.00983 |
| 3 | 283 | 4 | 14.7 | 2.23 | 46.91 | 210.094076 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 479.18 | 15.36 | 1.60311 / 60.7 | element 1 |
| 2 | -21237.43 | 0.52 | air |  |
| 3 | 252.81 | 6.64 | 1.804 / 46.6 | element 2 |
| 4 | 74.75 | 30.46 | air |  |
| 5 | 1101.35 | 16.04 | 1.63636 / 35.4 | element 3 |
| 6 | -207.87 | 2.7 | air |  |
| 7 | -186.83 | 4.85 | 1.816 / 46.6 | element 4 |
| 8 | 321.36 | 4.17 | air |  |
| 9 | 123.97 | 10.54 | 1.80518 / 25.4 | element 5 |
| 10 | 231.17 | d10 | air |  |
| 11 | 142.08 | 11.83 | 1.7725 / 49.6 | element 6 |
| 12 | 1212.17 | 7.64 | air |  |
| 13 | 95.57 | 13.59 | 1.713 / 53.8 | element 7 |
| 14 | 282.55 | 0.45 | air |  |
| 15 | 87.69 | 11.11 | 1.60311 / 60.7 | element 8 |
| 16 | 183.77 | 4.98 | air |  |
| 17 | 3926.24 | 9.99 | 1.84666 / 23.9 | element 9 |
| 18 | 59.48 | 9.96 | air |  |
| 19 | 272.38 | 11.18 | 1.7495 / 35.3 | element 10 |
| 20 | -158.35 | d20 | air |  |
| 21 | -323 | 10.2 | 1.60342 / 38 | element 11 |
| 22 | -180.6 | 6.23 | 1.79952 / 42.2 | element 12 |
| 23 | 230.61 | 3.52 | air |  |
| 24 | 269.25 | 8.94 | 1.6398 / 34.5 | element 13 |
| 25 | -277.18 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 193 | mm | 0.772 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 283 | mm | 1.13 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says only that it is in the second lens group.
