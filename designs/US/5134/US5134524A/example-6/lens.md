# Zoom lens, 12 elements, 1 to 5.57 mm, f/1.8 to 2.4

- lens: US5134524A/example-6
- source: US5134524A
- example: Example 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.57
- f_number: 1.8 to 2.4
- half_field_deg: 24.55 to 4.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focus type zoom lens". It has 12
elements with spherical surfaces only. The focal length is 1 to 5.57 mm at f/1.8 to 2.4, with a half
field of 24.55 to 4.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.8 | 24.55 | 0.13 | 1.48 | 0.7 | 0.829016 |
| 2 | 2.49 | not given | not given | 2 | 0.63 | 0.51 | 1.019747 |
| 3 | 5.57 | 2.4 | 4.7 | 3.09 | 0.13 | 0.96 | 0.576274 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.544 | 0.15 | 1.80518 / 25.4 | element 1 |
| 2 | 3.912 | 0.526 | 1.51633 / 64.1 | element 2 |
| 3 | -14.433 | 0.021 | air |  |
| 4 | 3.148 | 0.365 | 1.71999 / 50.3 | element 3 |
| 5 | 9.833 | d5 | air |  |
| 6 | 3.985 | 0.086 | 1.834 / 37.2 | element 4 |
| 7 | 0.779 | 0.278 | air |  |
| 8 | -0.949 | 0.086 | 1.51742 / 52.4 | element 5 |
| 9 | 1.329 | 0.268 | 1.84666 / 23.9 | element 6 |
| 10 | -4.089 | d10 | air |  |
| 11 | infinity | 0.12 | air | stop |
| 12 | 4.856 | 0.333 | 1.6968 / 55.5 | element 7 |
| 13 | -1.71 | 0.062 | air |  |
| 14 | -1.368 | 0.086 | 1.80518 / 25.4 | element 8 |
| 15 | -3.129 | 0.016 | air |  |
| 16 | 1.603 | 0.204 | 1.51633 / 64.1 | element 9 |
| 17 | 3.124 | d17 | air |  |
| 18 | 3.212 | 0.086 | 1.84666 / 23.9 | element 10 |
| 19 | 1.607 | 0.078 | air |  |
| 20 | 5.453 | 0.268 | 1.60311 / 60.7 | element 11 |
| 21 | -2.315 | 0.016 | air |  |
| 22 | 2.028 | 0.258 | 1.51633 / 64.1 | element 12 |
| 23 | infinity | 0.537 | air |  |
| 24 | infinity | 0.645 | 1.51633 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 2.49 | mm | 0.00996 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 5.57 | mm | 0.0223 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
