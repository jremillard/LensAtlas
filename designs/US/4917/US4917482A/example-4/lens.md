# Zoom lens, 15 elements, 36.01 to 102 mm, f/3.6 to 4.6

- lens: US4917482A/example-4
- source: US4917482A
- example: Example 4, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 36.01 to 102
- f_number: 3.6 to 4.6
- half_field_deg: 32.3 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact zoom lens system capable
of high zoom ratio and having coverage of a wide visual field". It has 15 elements with spherical
surfaces only. The focal length is 36.01 to 102 mm at f/3.6 to 4.6, with a half field of 32.3 to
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

| position | focal length | F-number | half field (deg) | d6 | d13 | d24 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 36.01 | 3.6 | 32.3 | 1.2 | 20.543 | 7.463 | 40.18455 |
| 2 | 50 | not given | not given | 6.273 | 12.543 | 12.488 | 40.59302 |
| 3 | 85 | not given | not given | 14.709 | 4.548 | 14.262 | 46.08559 |
| 4 | 102 | 4.6 | 11.6 | 17.895 | 2.5 | 9 | 56.17545 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.826 | 1.9 | 1.80518 / 25.4 | element 1 |
| 2 | 30.35 | 0.109 | air |  |
| 3 | 30.661 | 6.655 | 1.60311 / 60.7 | element 2 |
| 4 | 70.885 | 0.1 | air |  |
| 5 | 36.988 | 5.3 | 1.60311 / 60.7 | element 3 |
| 6 | 279.853 | d6 | air |  |
| 7 | 125.955 | 1.2 | 1.83481 / 42.7 | element 4 |
| 8 | 17.82 | 4 | air |  |
| 9 | -52.065 | 1.5 | 1.80518 / 25.4 | element 5 |
| 10 | -40.385 | 1 | 1.6968 / 55.5 | element 6 |
| 11 | 24.387 | 4.347 | air |  |
| 12 | 33.936 | 2.498 | 1.80518 / 25.4 | element 7 |
| 13 | 356.199 | d13 | air |  |
| 14 | 37.084 | 2.7 | 1.83481 / 42.7 | element 8 |
| 15 | -117.372 | 0.1 | air |  |
| 16 | 21.577 | 2.5 | 1.7725 / 49.6 | element 9 |
| 17 | 50.256 | 0.733 | air |  |
| 18 | 289.39 | 1.1 | 1.80518 / 25.4 | element 10 |
| 19 | 34.461 | 5.345 | air |  |
| 20 | 287.5 | 1 | 1.834 / 37.2 | element 11 |
| 21 | 14.319 | 4.3 | 1.48749 / 70.2 | element 12 |
| 22 | -35.909 | 0.1 | air |  |
| 23 | 83.696 | 2 | 1.60342 / 38 | element 13 |
| 24 | -104.41 | d24 | air |  |
| 25 | -43.168 | 1.35 | 1.834 / 37.2 | element 14 |
| 26 | 40.373 | 0.973 | air |  |
| 27 | 42.446 | 4.809 | 1.56732 / 42.8 | element 15 |
| 28 | -32.66 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.01 | mm | 0.144 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 85 | mm | 0.34 | printed | lens table of Example 4 in text.md |
| f_4 | focal length | position 4 | 102 | mm | 0.408 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.18 | mm | 0.161 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.09 | mm | 0.156 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 46.08 | mm | 0.184 | printed | lens table of Example 4 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 56.16 | mm | 0.225 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 51.7728),
  `bf_2` (calculated 40.593). The patent prints spaces for this position that do not give them.
