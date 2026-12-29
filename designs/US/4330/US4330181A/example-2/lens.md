# Zoom lens, 15 elements, 52.01 to 194 mm, f/2.9 to 5.5

- lens: US4330181A/example-2
- source: US4330181A
- example: Example 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 52.01 to 194
- f_number: 2.9 to 5.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact zoom lens". It has 15
elements with spherical surfaces only. The focal length is 52.01 to 194 mm at f/2.9 to 5.5. The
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

| position | focal length | F-number | half field (deg) | d5 | d12 | d26 |
|---|---|---|---|---|---|---|
| 1 | 52.01 | 2.9 | not given | 3.8 | 30.96 | 36.896509 |
| 2 | 70 | not given | not given | 11.59 | 23.16 | 44.218466 |
| 3 | 130 | not given | not given | 24.71 | 10.04 | 66.061479 |
| 4 | 194 | 5.5 | not given | 31.42 | 3.33 | 87.001307 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.698 | 2.89 | 1.48749 / 70.1 | element 1 |
| 2 | 145.567 | 0.1 | air |  |
| 3 | 120.944 | 1.2 | 1.6398 / 34.6 | element 2 |
| 4 | 43.381 | 9.73 | 1.48749 / 70.1 | element 3 |
| 5 | -138.37 | d5 | air |  |
| 6 | -201.499 | 1.2 | 1.618 / 63.4 | element 4 |
| 7 | 19.335 | 9.58 | 1.6398 / 34.6 | element 5 |
| 8 | -64.384 | 0.12 | air |  |
| 9 | -75.274 | 1.3 | 1.7725 / 49.6 | element 6 |
| 10 | 63.62 | 4.15 | air |  |
| 11 | -31.785 | 1.11 | 1.6223 / 53.2 | element 7 |
| 12 | -112.736 | d12 | air |  |
| 13 | 175.956 | 1.2 | 1.7618 / 27.1 | element 8 |
| 14 | 32.036 | 5.58 | 1.618 / 63.4 | element 9 |
| 15 | -82.062 | 0.14 | air |  |
| 16 | 25.263 | 7.66 | 1.618 / 63.4 | element 10 |
| 17 | 127.432 | 0.08 | air |  |
| 18 | 22.961 | 8.38 | 1.48749 / 70.1 | element 11 |
| 19 | -75.531 | 2.86 | 1.816 / 46.8 | element 12 |
| 20 | 19.243 | 1.92 | air |  |
| 21 | 40.71 | 4.46 | 1.72825 / 28.5 | element 13 |
| 22 | -61.155 | 0.1 | air |  |
| 23 | -57.625 | 11.29 | 1.816 / 46.8 | element 14 |
| 24 | -28.277 | 2.14 | air |  |
| 25 | -19.412 | 1.2 | 1.883 / 41 | element 15 |
| 26 | -106.468 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.01 | mm | 0.208 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 130 | mm | 0.52 | printed | lens table of Example 2 in text.md |
| f_4 | focal length | position 4 | 194 | mm | 0.776 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
