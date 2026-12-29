# Zoom lens, 16 elements, 32.5 to 107.9 mm

- lens: US4756608A/example-3
- source: US4756608A
- example: Example 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 32.5 to 107.9
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "High zoom-ratio finite-distance
zoom lens". It has 16 elements with spherical surfaces only. The focal length is 32.5 to 107.9 mm.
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
| 1 | 32.5 | not given | not given | 2.3 | 17.749 | 13.031 | 47.907263 |
| 2 | 107.9 | not given | not given | 27.75 | 2 | 3.45 | 45.74712 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1320.564 | 3.4 | 1.59551 / 39.2 | element 1 |
| 2 | 68.727 | 3.292 | air |  |
| 3 | 74.591 | 12.243 | 1.618 / 63.4 | element 2 |
| 4 | -192.688 | 0.25 | air |  |
| 5 | 74.502 | 2.85 | 1.80518 / 25.4 | element 3 |
| 6 | 49.504 | 8.024 | 1.48749 / 70.1 | element 4 |
| 7 | 158.671 | 0.128 | air |  |
| 8 | 42.831 | 7.943 | 1.618 / 63.4 | element 5 |
| 9 | 140.48 | d9 | air |  |
| 10 | -684.017 | 1.5 | 1.7725 / 49.6 | element 6 |
| 11 | 16.28 | 1.107 | air |  |
| 12 | 34.531 | 1.4 | 1.7725 / 49.6 | element 7 |
| 13 | 18.492 | 2.291 | air |  |
| 14 | -35.897 | 1.3 | 1.6968 / 55.5 | element 8 |
| 15 | 119.666 | 0.1 | air |  |
| 16 | 29.082 | 2.5 | 1.80518 / 25.4 | element 9 |
| 17 | -150.836 | d17 | air |  |
| 18 | 39.987 | 1.7 | 1.6968 / 55.5 | element 10 |
| 19 | 95.778 | d19 | air |  |
| 20 | 15.953 | 2.4 | 1.6968 / 55.5 | element 11 |
| 21 | 36.985 | 2.074 | air |  |
| 22 | -35.833 | 1.3 | 1.53172 / 48.9 | element 12 |
| 23 | 192.527 | 3.339 | air |  |
| 24 | 37.018 | 1.5 | 1.834 / 37.2 | element 13 |
| 25 | 14.096 | 8.9 | 1.48749 / 70.1 | element 14 |
| 26 | -14.096 | 1.958 | air |  |
| 27 | -12.279 | 1.5 | 1.83481 / 42.7 | element 15 |
| 28 | -21.801 | 0.1 | air |  |
| 29 | 35.301 | 3 | 1.54072 / 47.2 | element 16 |
| 30 | 161.685 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 32.5 | mm | 0.13 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 50.23 | mm | 0.201 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 107.9 | mm | 0.432 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 76.18 | mm | 0.305 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 47.9073),
  `bf_2` (calculated 45.7471). The patent means something else, or the number was misread.
