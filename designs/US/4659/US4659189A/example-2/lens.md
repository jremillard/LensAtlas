# Zoom lens, 15 elements, 100 to 300 mm, f/5.6

- lens: US4659189A/example-2
- source: US4659189A
- example: Example 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 300
- f_number: 5.6
- half_field_deg: 12.2 to 4.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of reduced total length". It has 15
elements with spherical surfaces only. The focal length is 100 to 300 mm at f/5.6, with a half field
of 12.2 to 4.12 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 5.6 | 12.2 | 5.5063 | 38.4072 | 10.0201 | 80.035833 |
| 2 | 200 | not given | not given | 47.4063 | 20.8317 | 6.6455 | 80.031152 |
| 3 | 300 | not given | 4.125 | 61.2863 | 3.3863 | 17.1509 | 80.021823 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.367 | 2.95 | 1.76182 / 26.6 | element 1 |
| 2 | 89.272 | 0.04 | air |  |
| 3 | 87.827 | 7.86 | 1.43387 / 95.1 | element 2 |
| 4 | -377.237 | 0.2 | air |  |
| 5 | 105.007 | 4.92 | 1.48749 / 70.1 | element 3 |
| 6 | 1667.581 | d6 | air |  |
| 7 | -300.275 | 1.42 | 1.6968 / 55.5 | element 4 |
| 8 | 53.985 | 4.49 | air |  |
| 9 | -53.581 | 1.42 | 1.6968 / 55.5 | element 5 |
| 10 | 53.649 | 3.41 | 1.84666 / 23.9 | element 6 |
| 11 | -31457.102 | d11 | air |  |
| 12 | 102.463 | 5.36 | 1.51742 / 52.4 | element 7 |
| 13 | -32.436 | 2.26 | 1.80518 / 25.4 | element 8 |
| 14 | -58.526 | d14 | air |  |
| 15 | 23.486 | 7.86 | 1.55963 / 61.2 | element 9 |
| 16 | -271.472 | 1.97 | 1.7725 / 49.6 | element 10 |
| 17 | 91.173 | 1.18 | air |  |
| 18 | 35.431 | 2.46 | 1.834 / 37.2 | element 11 |
| 19 | 14.363 | 6.68 | 1.60729 / 49.2 | element 12 |
| 20 | 43.732 | 7.85 | air |  |
| 21 | 260.534 | 2.69 | 1.57501 / 41.5 | element 13 |
| 22 | -42.597 | 2.93 | air |  |
| 23 | -21.314 | 1.62 | 1.816 / 46.6 | element 14 |
| 24 | 28.523 | 4.85 | 1.5927 / 35.3 | element 15 |
| 25 | -48.082 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 300 | mm | 1.2 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
