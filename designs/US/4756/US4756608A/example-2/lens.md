# Zoom lens, 15 elements, 36.13 to 117.8 mm

- lens: US4756608A/example-2
- source: US4756608A
- example: Example 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.13 to 117.8
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "High zoom-ratio finite-distance
zoom lens". It has 15 elements with spherical surfaces only. The focal length is 36.13 to 117.8 mm.
The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 | d17 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 36.13 | not given | not given | 2.3 | 21.349 | 10.976 | 52.985608 |
| 2 | 117.8 | not given | not given | 28.63 | 2.5 | 3.5 | 44.222627 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 168.138 | 3.5 | 1.60342 / 38 | element 1 |
| 2 | 58.686 | 3.989 | air |  |
| 3 | 63.616 | 12 | 1.618 / 63.4 | element 2 |
| 4 | -465.854 | 0.1 | air |  |
| 5 | 90.013 | 2.85 | 1.80518 / 25.4 | element 3 |
| 6 | 54.096 | 8 | 1.48749 / 70.1 | element 4 |
| 7 | 169.871 | 0.2 | air |  |
| 8 | 45.588 | 7.9 | 1.618 / 63.4 | element 5 |
| 9 | 198.737 | d9 | air |  |
| 10 | 2818.623 | 1.5 | 1.7725 / 49.6 | element 6 |
| 11 | 13.866 | 3.373 | air |  |
| 12 | -43.348 | 1.4 | 1.7725 / 49.6 | element 7 |
| 13 | 43.348 | 0.411 | air |  |
| 14 | 25.982 | 2.7 | 1.80518 / 25.4 | element 8 |
| 15 | -220.685 | d15 | air |  |
| 16 | 44.514 | 1.7 | 1.6968 / 55.5 | element 9 |
| 17 | 101.824 | d17 | air |  |
| 18 | 16.552 | 2.4 | 1.6968 / 55.5 | element 10 |
| 19 | 28.403 | 3.22 | air |  |
| 20 | -22.1 | 1.4 | 1.53172 / 48.9 | element 11 |
| 21 | -43.52 | 2.528 | air |  |
| 22 | 48.045 | 1.5 | 1.834 / 37.2 | element 12 |
| 23 | 16.043 | 8.5 | 1.48749 / 70.1 | element 13 |
| 24 | -16.043 | 3.603 | air |  |
| 25 | -13.443 | 1.5 | 1.8061 / 40.9 | element 14 |
| 26 | -22.439 | 0.1 | air |  |
| 27 | 39.713 | 3.2 | 1.54814 / 45.8 | element 15 |
| 28 | 309.057 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.13 | mm | 0.145 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 55.9 | mm | 0.224 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 117.8 | mm | 0.471 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 82.23 | mm | 0.329 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 52.9856),
  `bf_2` (calculated 44.2226). The patent means something else, or the number was misread.
