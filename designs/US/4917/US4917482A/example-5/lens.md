# Zoom lens, 16 elements, 36.11 to 102 mm, f/3.6 to 4.6

- lens: US4917482A/example-5
- source: US4917482A
- example: Example 5, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 36.11 to 102
- f_number: 3.6 to 4.6
- half_field_deg: 32.4 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact zoom lens system capable
of high zoom ratio and having coverage of a wide visual field". It has 16 elements with spherical
surfaces only. The focal length is 36.11 to 102 mm at f/3.6 to 4.6, with a half field of 32.4 to
11.6 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 | d26 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 36.11 | 3.6 | 32.4 | 1.2 | 20.349 | 6.236 | 40.50333 |
| 2 | 50 | not given | not given | 6.737 | 12.585 | 11.367 | 40.50275 |
| 3 | 85 | not given | not given | 15.493 | 4.53 | 14.388 | 44.53938 |
| 4 | 102 | 4.6 | 11.6 | 19.016 | 2.5 | 9 | 54.57452 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.368 | 1.9 | 1.80518 / 25.4 | element 1 |
| 2 | 29.67 | 0 | air |  |
| 3 | 29.67 | 6.137 | 1.60311 / 60.7 | element 2 |
| 4 | 69.013 | 0.1 | air |  |
| 5 | 39.609 | 5.3 | 1.60311 / 60.7 | element 3 |
| 6 | 262.071 | d6 | air |  |
| 7 | 133.017 | 1.2 | 1.83481 / 42.7 | element 4 |
| 8 | 17.481 | 4 | air |  |
| 9 | -53.536 | 1.5 | 1.80518 / 25.4 | element 5 |
| 10 | -41.879 | 1.2 | 1.6968 / 55.5 | element 6 |
| 11 | 24.141 | 3.146 | air |  |
| 12 | 34.754 | 1.7 | 1.80518 / 25.4 | element 7 |
| 13 | 71.983 | 0.3 | air |  |
| 14 | 41.717 | 1.5 | 1.80518 / 25.4 | element 8 |
| 15 | 115.126 | d15 | air |  |
| 16 | 32.925 | 2.9 | 1.83481 / 42.7 | element 9 |
| 17 | -108.673 | 0.1 | air |  |
| 18 | 21.713 | 2.5 | 1.7725 / 49.6 | element 10 |
| 19 | 53.475 | 0.722 | air |  |
| 20 | 779.405 | 1.1 | 1.80518 / 25.4 | element 11 |
| 21 | 32.872 | 4.732 | air |  |
| 22 | 305.579 | 1 | 1.834 / 37.2 | element 12 |
| 23 | 13.71 | 4.3 | 1.48749 / 70.2 | element 13 |
| 24 | -38.43 | 0.1 | air |  |
| 25 | 81.192 | 2 | 1.60342 / 38 | element 14 |
| 26 | -97.926 | d26 | air |  |
| 27 | -46.358 | 1.35 | 1.834 / 37.2 | element 15 |
| 28 | 40 | 1.494 | air |  |
| 29 | 44.344 | 4.941 | 1.56732 / 42.8 | element 16 |
| 30 | -33.411 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.11 | mm | 0.144 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 85 | mm | 0.34 | printed | lens table of Example 5 in text.md |
| f_4 | focal length | position 4 | 102 | mm | 0.408 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.5 | mm | 0.162 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39 | mm | 0.156 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 44.53 | mm | 0.178 | printed | lens table of Example 5 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 54.56 | mm | 0.218 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 51.7838),
  `bf_2` (calculated 40.5027). The patent prints spaces for this position that do not give them.
