# Zoom lens, 12 elements, 72 to 145 mm, f/3.5

- lens: US4232942A/example-3
- source: US4232942A
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72 to 145
- f_number: 3.5
- half_field_deg: 16.7 to 8.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optically compensated zoom lens". It has 12
elements with spherical surfaces only. The focal length is 72 to 145 mm at f/3.5, with a half field
of 16.7 to 8.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d13 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 72 | 3.5 | 16.7 | 7.664 | 34.522 | 6.6 | 80.29081 |
| 2 | 107 | 3.5 | not given | 25.864 | 16.322 | 24.8 | 80.25658 |
| 3 | 145 | 3.5 | 8.5 | 39.514 | 2.672 | 38.45 | 80.255531 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.243 | 2.7 | 1.7552 / 27.5 | element 1 |
| 2 | 63.55 | 10.5 | 1.66672 / 48.3 | element 2 |
| 3 | -328.059 | d3 | air |  |
| 4 | -116.516 | 2 | 1.60311 / 60.7 | element 3 |
| 5 | 88.058 | 3.2 | air |  |
| 6 | -134.676 | 2 | 1.60311 / 60.7 | element 4 |
| 7 | 46.494 | 4 | 1.7552 / 27.5 | element 5 |
| 8 | 203.229 | d8 | air |  |
| 9 | -586.221 | 4 | 1.60311 / 60.7 | element 6 |
| 10 | -74.988 | 0.15 | air |  |
| 11 | 77.079 | 5 | 1.60311 / 60.7 | element 7 |
| 12 | -57.304 | 1.8 | 1.7552 / 27.5 | element 8 |
| 13 | -405.975 | d13 | air |  |
| 14 | -61.151 | 1.8 | 1.53996 / 59.5 | element 9 |
| 15 | 349.769 | 0.15 | air |  |
| 16 | 49.582 | 4 | 1.66755 / 41.9 | element 10 |
| 17 | -181.288 | 9.98 | air |  |
| 18 | -71.788 | 1.5 | 1.6398 / 34.5 | element 11 |
| 19 | 39.074 | 7 | air |  |
| 20 | 114.002 | 4 | 1.6968 / 55.5 | element 12 |
| 21 | -47.524 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72 | mm | 0.288 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 107 | mm | 0.428 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 145 | mm | 0.58 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
