# Zoom lens, 16 elements, 36.3 to 121.8 mm

- lens: US4756608A/example-1
- source: US4756608A
- example: Example 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.3 to 121.8
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "High zoom-ratio finite-distance
zoom lens". It has 16 elements with spherical surfaces only. The focal length is 36.3 to 121.8 mm.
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

| position | focal length | F-number | half field (deg) | d9 | d17 | d19 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 36.3 | not given | not given | 2.3 | 20.505 | 11.618 | 52.975637 |
| 2 | 121.8 | not given | not given | 28.42 | 2.5 | 3.5 | 42.74941 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 159.718 | 3.5 | 1.60342 / 38 | element 1 |
| 2 | 63.584 | 1.956 | air |  |
| 3 | 67 | 11.3 | 1.618 / 63.4 | element 2 |
| 4 | -722.505 | 0.25 | air |  |
| 5 | 77.216 | 2.85 | 1.80518 / 25.4 | element 3 |
| 6 | 48.651 | 8.2 | 1.48749 / 70.1 | element 4 |
| 7 | 143.202 | 0.2 | air |  |
| 8 | 45.47 | 7.9 | 1.618 / 63.4 | element 5 |
| 9 | 194.955 | d9 | air |  |
| 10 | -1608.176 | 1.5 | 1.7725 / 49.6 | element 6 |
| 11 | 15 | 1.333 | air |  |
| 12 | 31.514 | 1.45 | 1.6968 / 55.5 | element 7 |
| 13 | 20.769 | 2.223 | air |  |
| 14 | -42.3 | 1.4 | 1.6968 / 55.5 | element 8 |
| 15 | 73.875 | 0.1 | air |  |
| 16 | 26.65 | 2.7 | 1.80518 / 25.4 | element 9 |
| 17 | -725.128 | d17 | air |  |
| 18 | 45.821 | 1.7 | 1.6968 / 55.5 | element 10 |
| 19 | 125.182 | d19 | air |  |
| 20 | 19.823 | 2.4 | 1.6968 / 55.5 | element 11 |
| 21 | 47.326 | 2.834 | air |  |
| 22 | -25.362 | 1.4 | 1.53172 / 48.9 | element 12 |
| 23 | -45.096 | 3.776 | air |  |
| 24 | 106.198 | 1.5 | 1.834 / 37.2 | element 13 |
| 25 | 17.35 | 8.5 | 1.48749 / 70.1 | element 14 |
| 26 | -17.35 | 4.162 | air |  |
| 27 | -15.6 | 1.5 | 1.8061 / 40.9 | element 15 |
| 28 | -26.112 | 0.1 | air |  |
| 29 | 46.238 | 3.2 | 1.54814 / 45.8 | element 16 |
| 30 | -184.648 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.3 | mm | 0.145 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 55.9 | mm | 0.224 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 121.8 | mm | 0.487 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 82 | mm | 0.328 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 52.9756),
  `bf_2` (calculated 42.7494). The patent means something else, or the number was misread.
