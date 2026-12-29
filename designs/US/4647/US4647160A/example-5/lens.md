# Zoom lens, 10 elements, 100 to 183 mm, f/3.5 to 4.5

- lens: US4647160A/example-5
- source: US4647160A
- example: Example 5, in text.md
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
| 1 | 100 | 3.5 | 36.9 | 74.17 | 3.79 | 135.166456 |
| 2 | 137.9 | not given | not given | 31.16 | 31.77 | 135.384656 |
| 3 | 183 | 4.5 | 22.2 | 3.24 | 65.02 | 135.718392 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 527.97 | 10.61 | 1.60311 / 60.7 | element 1 |
| 2 | -835.09 | 0.69 | air |  |
| 3 | 834.67 | 4.98 | 1.8061 / 40.9 | element 2 |
| 4 | 62.46 | 17.27 | air |  |
| 5 | 664.3 | 4.39 | 1.804 / 46.6 | element 3 |
| 6 | 117.47 | 6.79 | air |  |
| 7 | 94.41 | 12.65 | 1.80518 / 25.4 | element 4 |
| 8 | 557.13 | d8 | air |  |
| 9 | 233.32 | 8.37 | 1.6228 / 57 | element 5 |
| 10 | -266.37 | 7.94 | air |  |
| 11 | 68.97 | 10.57 | 1.713 / 53.8 | element 6 |
| 12 | 265.65 | 0.52 | air |  |
| 13 | 134.55 | 9.15 | 1.56732 / 42.8 | element 7 |
| 14 | 268.61 | 4.89 | air |  |
| 15 | -172.48 | 13.01 | 1.84666 / 23.9 | element 8 |
| 16 | 65.89 | 6.7 | air |  |
| 17 | 382 | 10.99 | 1.62004 / 36.3 | element 9 |
| 18 | -68.01 | d18 | air |  |
| 19 | 137.93 | 5.17 | 1.48749 / 70.1 | element 10 |
| 20 | 113.6 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 137.9 | mm | 0.552 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 183 | mm | 0.732 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text prefers a place inside or next to the second unit, which begins with surface 9.
