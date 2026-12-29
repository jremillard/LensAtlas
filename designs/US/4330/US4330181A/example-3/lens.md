# Zoom lens, 15 elements, 52.01 to 194 mm, f/2.9 to 5.8

- lens: US4330181A/example-3
- source: US4330181A
- example: Example 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 52.01 to 194
- f_number: 2.9 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact zoom lens". It has 15
elements with spherical surfaces only. The focal length is 52.01 to 194 mm at f/2.9 to 5.8. The
table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d27 |
|---|---|---|---|---|---|---|
| 1 | 52.01 | 2.9 | not given | 1.77 | 27.44 | 36.915392 |
| 2 | 70 | not given | not given | 9.06 | 20.14 | 44.284068 |
| 3 | 130 | not given | not given | 21.36 | 7.84 | 66.282109 |
| 4 | 194 | 5.8 | not given | 27.68 | 1.52 | 87.4186 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.463 | 5.73 | 1.48749 / 70.1 | element 1 |
| 2 | 232.301 | 0.1 | air |  |
| 3 | 125.51 | 1.6 | 1.64769 / 33.8 | element 2 |
| 4 | 43.622 | 1.61 | air |  |
| 5 | 43.955 | 10.52 | 1.48749 / 70.1 | element 3 |
| 6 | -128.26 | d6 | air |  |
| 7 | -151.637 | 1.4 | 1.64 / 60.2 | element 4 |
| 8 | 20.251 | 9.64 | 1.64769 / 33.8 | element 5 |
| 9 | -57.769 | 0.1 | air |  |
| 10 | -82.471 | 1.3 | 1.7725 / 49.6 | element 6 |
| 11 | 65.005 | 4.4 | air |  |
| 12 | -28.276 | 1.3 | 1.6172 / 54 | element 7 |
| 13 | -94.64 | d13 | air |  |
| 14 | 181.414 | 1.2 | 1.7618 / 27.1 | element 8 |
| 15 | 30.521 | 6.2 | 1.64 / 60.2 | element 9 |
| 16 | -81.897 | 0.14 | air |  |
| 17 | 25.123 | 7.98 | 1.64 / 60.2 | element 10 |
| 18 | 111.479 | 0.1 | air |  |
| 19 | 23.363 | 8.41 | 1.48749 / 70.1 | element 11 |
| 20 | -69.85 | 3.43 | 1.816 / 46.8 | element 12 |
| 21 | 19.018 | 2.15 | air |  |
| 22 | 38.478 | 5.35 | 1.71736 / 29.5 | element 13 |
| 23 | -62.2 | 0.27 | air |  |
| 24 | -59.154 | 6.61 | 1.816 / 46.8 | element 14 |
| 25 | -27.907 | 2.15 | air |  |
| 26 | -18.89 | 1.2 | 1.883 / 41 | element 15 |
| 27 | -100.511 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.01 | mm | 0.208 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 130 | mm | 0.52 | printed | lens table of Example 3 in text.md |
| f_4 | focal length | position 4 | 194 | mm | 0.776 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
