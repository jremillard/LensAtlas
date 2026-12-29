# Zoom lens, 8 elements, 39 to 104.82 mm, f/4.1 to 8.27

- lens: US5574599A/example-6
- source: US5574599A
- example: Example 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 104.82
- f_number: 4.1 to 8.27
- half_field_deg: 29 to 11.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and zooming method". It has 8
elements with spherical surfaces only. The focal length is 39 to 104.82 mm at f/4.1 to 8.27, with a
half field of 29 to 11.65 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 39 | 4.1 | 29 | 22.09 | 10.06 | 23.180076 |
| 2 | 56.32 | not given | not given | 11.69 | 8 | 35.899589 |
| 3 | 104.82 | 8.27 | 11.65 | 0.84 | 4.47 | 71.396035 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -103.674 | 1.4 | 1.7432 / 49.3 | element 1 |
| 2 | 20.567 | 2.61 | air |  |
| 3 | 24.451 | 3.6 | 1.69895 / 30.1 | element 2 |
| 4 | 103.654 | d4 | air |  |
| 5 | 42.474 | 3 | 1.51633 / 64.2 | element 3 |
| 6 | -42.474 | 0.3 | air |  |
| 7 | 17.057 | 3.85 | 1.51633 / 64.2 | element 4 |
| 8 | 58.696 | 0.85 | air |  |
| 9 | -62.761 | 6.8 | 1.84666 / 23.9 | element 5 |
| 10 | 19.768 | 0.46 | air |  |
| 11 | 33.572 | 3 | 1.69895 / 30.1 | element 6 |
| 12 | -33.572 | d12 | air |  |
| 13 | -57.073 | 2.5 | 1.60342 / 38 | element 7 |
| 14 | -20.411 | 4.28 | air |  |
| 15 | -16.114 | 1.1 | 1.60311 / 60.7 | element 8 |
| 16 | 376.813 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 56.32 | mm | 0.225 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 104.82 | mm | 0.419 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
