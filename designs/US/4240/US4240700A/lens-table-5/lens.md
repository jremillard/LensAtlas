# Zoom lens, 11 elements, 28.978 to 77.5 mm

- lens: US4240700A/lens-table-5
- source: US4240700A
- example: Lens table 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.978 to 77.5
- f_number: not given
- half_field_deg: 39 to 15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kabushiki Kaisha from the patent "Wide angle zoom lens having a high
variation ratio". It has 11 elements with spherical surfaces only. The focal length is 28.978 to
77.5 mm, with a half field of 39 to 15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 28.978 | not given | 39 | 0.78 | 17.85 | 21.91 | 42.182095 |
| 2 | not given | not given | not given | 11.68 | 6.95 | 12.33 | 51.759075 |
| 3 | 77.5 | not given | 15 | 17.66 | 0.97 | 2.43 | 61.665844 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.227 | 1.39 | 1.84666 / 23.9 | element 1 |
| 2 | 33.485 | 7.28 | 1.6968 / 56.5 | element 2 |
| 3 | 208.25 | d3 | air |  |
| 4 | 131.553 | 1.2 | 1.883 / 40.8 | element 3 |
| 5 | 17.279 | 7.02 | air |  |
| 6 | -76.95 | 1.19 | 1.816 / 46.6 | element 4 |
| 7 | 42.13 | 0.1 | air |  |
| 8 | 30.339 | 4 | 1.80518 / 25.4 | element 5 |
| 9 | -2221.231 | d9 | air |  |
| 10 | 73.84 | 3.84 | 1.744 / 44.7 | element 6 |
| 11 | -248.553 | d11 | air |  |
| 12 | 49.7 | 1.61 | 1.816 / 46.6 | element 7 |
| 13 | 245 | 0.16 | air |  |
| 14 | 35.991 | 2.92 | 1.7725 / 49.6 | element 8 |
| 15 | -146.696 | 1.14 | air |  |
| 16 | -57.377 | 11.02 | 1.80518 / 25.4 | element 9 |
| 17 | 27.625 | 3.41 | air |  |
| 18 | -65.656 | 2.34 | 1.841 / 43.2 | element 10 |
| 19 | -32.889 | 0.1 | air |  |
| 20 | -106.721 | 2.32 | 1.816 / 46.6 | element 11 |
| 21 | -46.694 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.978 | mm | 0.116 | printed | lens table of Lens table 5 in text.md |
| f_3 | focal length | position 3 | 77.5 | mm | 0.31 | printed | lens table of Lens table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
