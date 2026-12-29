# Zoom lens, 14 elements, 100 to 300 mm, f/5.3 to 5.6

- lens: US4639096A/example-1
- source: US4639096A
- example: Example 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 300
- f_number: 5.3 to 5.6
- half_field_deg: 12.2 to 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "High range zoom lens". It has 14 elements
with spherical surfaces only. The focal length is 100 to 300 mm at f/5.3 to 5.6, with a half field
of 12.2 to 4.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 5.3 | 12.2 | 1.28 | 36.91 | 19.46 | 85.849972 |
| 2 | 172 | not given | not given | 28.98 | 20.42 | 27.69 | 85.181406 |
| 3 | 300 | 5.6 | 4.1 | 56.69 | 3.92 | 2.28 | 118.157913 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.88 | 3 | 1.80518 / 25.4 | element 1 |
| 2 | 58.28 | 6 | 1.48749 / 70.1 | element 2 |
| 3 | 120.21 | 0.2 | air |  |
| 4 | 76.71 | 5.5 | 1.48749 / 70.1 | element 3 |
| 5 | -968.74 | d5 | air |  |
| 6 | -87.77 | 2.4 | 1.84666 / 23.9 | element 4 |
| 7 | -48.21 | 1 | 1.6968 / 55.5 | element 5 |
| 8 | 92.49 | 2.97 | air |  |
| 9 | -74.47 | 2.1 | 1.80518 / 25.4 | element 6 |
| 10 | -37.9 | 1 | 1.7725 / 49.6 | element 7 |
| 11 | 2093.9 | d11 | air |  |
| 12 | 890.34 | 5.3 | 1.497 / 81.6 | element 8 |
| 13 | -29.58 | 2.4 | 1.84666 / 23.9 | element 9 |
| 14 | -41.36 | 0.1 | air |  |
| 15 | 90 | 3.3 | 1.48749 / 70.1 | element 10 |
| 16 | -122.55 | d16 | air |  |
| 17 | -39.46 | 2.5 | 1.61405 / 55 | element 11 |
| 18 | -197.33 | 14.9 | air |  |
| 19 | -402.2 | 4 | 1.7725 / 49.6 | element 12 |
| 20 | -49.56 | 25.81 | air |  |
| 21 | -31.89 | 2 | 1.7725 / 49.6 | element 13 |
| 22 | -36.55 | 0.1 | air |  |
| 23 | 224.31 | 4 | 1.63636 / 35.4 | element 14 |
| 24 | 74 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 172 | mm | 0.688 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 300 | mm | 1.2 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
