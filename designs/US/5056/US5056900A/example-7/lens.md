# Zoom lens, 13 elements, 1 to 5.7 mm, f/1.85 to 1.93

- lens: US5056900A/example-7
- source: US5056900A
- example: Example 7, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.7
- f_number: 1.85 to 1.93
- half_field_deg: 24 to 4.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 1 to 5.7 mm at f/1.85 to 1.93, with a half field of 24 to 4.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 24 | 0.19 | 2.4 | 0.25 | 0.816959 |
| 2 | 2.85 | not given | not given | 1.74 | 0.55 | 0.56 | 0.812644 |
| 3 | 5.7 | 1.93 | 4.5 | 2.34 | 0.36 | 0.14 | 0.818819 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.316 | 0.173 | 1.80518 / 25.4 | element 1 |
| 2 | 3.747 | 0.847 | 1.51633 / 64.1 | element 2 |
| 3 | -8.737 | 0.027 | air |  |
| 4 | 2.965 | 0.472 | 1.58913 / 61.2 | element 3 |
| 5 | 9.946 | d5 | air |  |
| 6 | 38.512 | 0.125 | 1.7725 / 49.6 | element 4 |
| 7 | 1.388 | 0.327 | air |  |
| 8 | -1.845 | 0.111 | 1.6968 / 55.5 | element 5 |
| 9 | 1.846 | 0.319 | 1.84666 / 23.9 | element 6 |
| 10 | infinity | d10 | air |  |
| 11 | -2.723 | 0.111 | 1.71299 / 53.8 | element 7 |
| 12 | -21.652 | d12 | air |  |
| 13 | 6.36 | 0.277 | 1.70154 / 41.2 | element 8 |
| 14 | -3.347 | 0.208 | air |  |
| 15 | infinity | 0.347 | air | stop |
| 16 | 4.488 | 0.333 | 1.744 / 44.8 | element 9 |
| 17 | -4.488 | 0.116 | air |  |
| 18 | -1.773 | 0.111 | 1.80518 / 25.4 | element 10 |
| 19 | 251.515 | 0.069 | air |  |
| 20 | 4.438 | 0.333 | 1.7725 / 49.6 | element 11 |
| 21 | -3.399 | 0.887 | air |  |
| 22 | 2.675 | 0.111 | 1.80518 / 25.4 | element 12 |
| 23 | 1.339 | 0.065 | air |  |
| 24 | 2.158 | 0.333 | 1.65844 / 50.9 | element 13 |
| 25 | -3.632 | 0.555 | air |  |
| 26 | infinity | 0.833 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 2.85 | mm | 0.0114 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 5.7 | mm | 0.051 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
