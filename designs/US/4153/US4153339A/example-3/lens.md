# Zoom lens, 10 elements, 1 to 1.5 mm

- lens: US4153339A/example-3
- source: US4153339A
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.5
- f_number: not given
- half_field_deg: 42 to 31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements with spherical
surfaces only. The focal length is 1 to 1.5 mm, with a half field of 42 to 31 degrees. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d19 |
|---|---|---|---|---|---|
| 1 | 1 | not given | 42 | 0.8279 | 1.539854 |
| 2 | 1.5 | not given | 31 | 0.0042 | 1.984475 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.3842 | 0.0958 | 1.72342 / 38 | element 1 |
| 2 | 1.2118 | 0.5087 | air |  |
| 3 | 10.0526 | 0.2553 | 1.61293 / 37 | element 2 |
| 4 | -4.0175 | 0.0772 | air |  |
| 5 | -4.4334 | 0.0833 | 1.7725 / 49.6 | element 3 |
| 6 | 1.0323 | 0.2002 | 1.71736 / 29.5 | element 4 |
| 7 | 1.2096 | 0.2483 | air |  |
| 8 | 1.5448 | 0.1931 | 1.64769 / 33.8 | element 5 |
| 9 | 25.0021 | d9 | air |  |
| 10 | 3.8104 | 0.1032 | 1.60729 / 59.4 | element 6 |
| 11 | -4.5371 | 0.0042 | air |  |
| 12 | 1.0844 | 0.176 | 1.60311 / 60.7 | element 7 |
| 13 | 2.3253 | 0.2681 | air |  |
| 14 | 1.4084 | 0.2059 | 1.60311 / 60.7 | element 8 |
| 15 | -5.2219 | 0.0976 | air |  |
| 16 | -1.2283 | 0.0625 | 1.80518 / 25.4 | element 9 |
| 17 | 1.1653 | 0.1039 | air |  |
| 18 | 93.5756 | 0.1327 | 1.70154 / 41.1 | element 10 |
| 19 | -0.8593 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 1.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
