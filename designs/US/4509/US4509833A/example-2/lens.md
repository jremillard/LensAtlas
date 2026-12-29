# Zoom lens, 14 elements, 100 to 283 mm, f/4

- lens: US4509833A/example-2
- source: US4509833A
- example: Example 2, in text.md
- type: zoom lens
- elements: 14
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
lens". It has 14 elements with spherical surfaces only. The focal length is 100 to 283 mm at f/4,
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

| position | focal length | F-number | half field (deg) | d10 | d20 | d26 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4 | 36.8 | 148.22 | 6.54 | 124.634406 |
| 2 | 193.5 | 4 | not given | 39.14 | 47.79 | 146.855778 |
| 3 | 283 | 4 | 14.7 | 2.06 | 86.35 | 167.661098 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 478.12 | 14.77 | 1.60311 / 60.7 | element 1 |
| 2 | 10315.69 | 0.52 | air |  |
| 3 | 253.12 | 6.66 | 1.804 / 46.6 | element 2 |
| 4 | 75.54 | 30.67 | air |  |
| 5 | 1101.72 | 15.35 | 1.63636 / 35.4 | element 3 |
| 6 | -208.37 | 2.41 | air |  |
| 7 | -185.42 | 4.86 | 1.816 / 46.6 | element 4 |
| 8 | 318.84 | 3.26 | air |  |
| 9 | 125.38 | 10.71 | 1.80518 / 25.4 | element 5 |
| 10 | 241.65 | d10 | air |  |
| 11 | 147.97 | 12.56 | 1.7725 / 49.6 | element 6 |
| 12 | 1194.62 | 7.93 | air |  |
| 13 | 98.74 | 12.81 | 1.713 / 53.8 | element 7 |
| 14 | 289.85 | 0.46 | air |  |
| 15 | 87.54 | 11.65 | 1.60311 / 60.7 | element 8 |
| 16 | 177.16 | 5.13 | air |  |
| 17 | 4281.04 | 11.63 | 1.84666 / 23.9 | element 9 |
| 18 | 61.8 | 9.95 | air |  |
| 19 | 309.96 | 11.02 | 1.7495 / 35.3 | element 10 |
| 20 | -159.49 | d20 | air |  |
| 21 | -505.79 | 7.02 | 1.59551 / 39.2 | element 11 |
| 22 | -205.2 | 6.9 | 1.79952 / 42.2 | element 12 |
| 23 | 298.69 | 4.39 | air |  |
| 24 | 347.59 | 2.76 | 1.62588 / 35.7 | element 13 |
| 25 | 172.44 | 8.36 | 1.6398 / 34.5 | element 14 |
| 26 | -376.97 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 193.5 | mm | 0.774 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 283 | mm | 1.13 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says only that it is in the second lens group.
