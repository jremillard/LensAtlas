# Zoom lens, 10 elements, 100 to 183 mm, f/3.5 to 4.5

- lens: US4647160A/example-3
- source: US4647160A
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 183
- f_number: 3.5 to 4.5
- half_field_deg: 36.9 to 22.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Small-sized wide angle zoom objective". It
has 10 elements with spherical surfaces only. The focal length is 100 to 183 mm at f/3.5 to 4.5,
with a half field of 36.9 to 22.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d18 | d20 |
|---|---|---|---|---|---|---|
| 1 | 100 | 3.5 | 36.9 | 73.17 | 3.79 | 136.164172 |
| 2 | 138 | not given | not given | 30.36 | 32.37 | 136.185444 |
| 3 | 183 | 4.5 | 22.2 | 2.57 | 66.33 | 136.207315 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 374.93 | 11.66 | 1.60311 / 60.7 | element 1 |
| 2 | -1407.76 | 0.69 | air |  |
| 3 | 581.66 | 4.98 | 1.8061 / 40.9 | element 2 |
| 4 | 61.37 | 17.44 | air |  |
| 5 | 721.08 | 4.39 | 1.7725 / 49.6 | element 3 |
| 6 | 123.67 | 7.67 | air |  |
| 7 | 94.58 | 11.69 | 1.80518 / 25.4 | element 4 |
| 8 | 368.29 | d8 | air |  |
| 9 | 231.88 | 8.58 | 1.5725 / 57.8 | element 5 |
| 10 | -232.39 | 6.9 | air |  |
| 11 | 62.52 | 10.22 | 1.713 / 53.8 | element 6 |
| 12 | 264.24 | 13.95 | air |  |
| 13 | -175.13 | 10.82 | 1.84666 / 23.9 | element 7 |
| 14 | 67.54 | 3.82 | air |  |
| 15 | 3053.4 | 6.11 | 1.59551 / 39.2 | element 8 |
| 16 | -264.5 | 0.69 | air |  |
| 17 | 558.05 | 9.17 | 1.63636 / 35.4 | element 9 |
| 18 | -78.28 | d18 | air |  |
| 19 | 137.93 | 5.17 | 1.48749 / 70.1 | element 10 |
| 20 | 116.59 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 138 | mm | 0.552 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 183 | mm | 0.732 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text prefers a place inside or next to the second unit, which begins with surface 9.
