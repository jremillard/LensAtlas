# Zoom lens, 9 elements, 39.13 to 104.75 mm, f/4.14 to 8.26

- lens: US5574599A/example-4
- source: US5574599A
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.13 to 104.75
- f_number: 4.14 to 8.26
- half_field_deg: 28.95 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and zooming method". It has 9
elements with spherical surfaces only. The focal length is 39.13 to 104.75 mm at f/4.14 to 8.26,
with a half field of 28.95 to 11.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d17 |
|---|---|---|---|---|---|---|
| 1 | 39.13 | 4.14 | 28.95 | 22.49 | 10.27 | 19.743402 |
| 2 | 50 | not given | not given | 14.28 | 10.18 | 25.755636 |
| 3 | 104.75 | 8.26 | 11.7 | 0.8 | 6.52 | 63.153428 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -137.67 | 1.35 | 1.79952 / 42.2 | element 1 |
| 2 | 22.27 | 2.78 | air |  |
| 3 | 26.333 | 3.2 | 1.80518 / 25.4 | element 2 |
| 4 | 79.737 | d4 | air |  |
| 5 | 30.649 | 2.8 | 1.51633 / 64.2 | element 3 |
| 6 | -62.659 | 0.15 | air |  |
| 7 | 19.637 | 3.8 | 1.51633 / 64.2 | element 4 |
| 8 | 151.584 | 0.65 | air |  |
| 9 | -59.244 | 6.5 | 1.80518 / 25.4 | element 5 |
| 10 | 20.064 | 0.53 | air |  |
| 11 | 36.108 | 3.69 | 1.68893 / 31.1 | element 6 |
| 12 | -36.108 | d12 | air |  |
| 13 | -59.123 | 2.5 | 1.51633 / 64.2 | element 7 |
| 14 | -21.628 | 5.29 | air |  |
| 15 | -16.174 | 1.1 | 1.713 / 53.8 | element 8 |
| 16 | 59.696 | 2.7 | 1.6668 / 33 | element 9 |
| 17 | -87.613 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.13 | mm | 0.157 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 104.75 | mm | 0.419 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
