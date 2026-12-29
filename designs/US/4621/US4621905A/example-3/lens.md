# Zoom lens, 14 elements, 1 to 5.7 mm, f/1.2 to 1.5

- lens: US4621905A/example-3
- source: US4621905A
- example: Example 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.7
- f_number: 1.2 to 1.5
- half_field_deg: 24.15 to 4.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Fast compact zoom lens". It has 14 elements
with spherical surfaces only. The focal length is 1 to 5.7 mm at f/1.2 to 1.5, with a half field of
24.15 to 4.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.2 | 24.15 | 0.1809 | 2.5863 | 0.3392 | 0.758912 |
| 2 | 2.8 | not given | not given | 1.9063 | 0.6451 | 0.5549 | 0.760108 |
| 3 | 5.7 | 1.5 | 4.5 | 2.6234 | 0.3349 | 0.148 | 0.763964 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.869 | 0.22 | 1.80518 / 25.4 | element 1 |
| 2 | 4.706 | 0.89 | 1.60311 / 60.7 | element 2 |
| 3 | -10.042 | 0.02 | air |  |
| 4 | 3.39 | 0.49 | 1.6968 / 55.5 | element 3 |
| 5 | 8.513 | d5 | air |  |
| 6 | 8.376 | 0.11 | 1.7725 / 49.6 | element 4 |
| 7 | 1.593 | 0.39 | air |  |
| 8 | -1.969 | 0.11 | 1.7725 / 49.6 | element 5 |
| 9 | 1.97 | 0.36 | 1.84666 / 23.9 | element 6 |
| 10 | -22.569 | d10 | air |  |
| 11 | -2.486 | 0.11 | 1.6968 / 55.5 | element 7 |
| 12 | -34.787 | d12 | air |  |
| 13 | 9.797 | 0.48 | 1.713 / 53.8 | element 8 |
| 14 | -2.477 | 0.47 | air |  |
| 15 | infinity | 0.23 | air | stop |
| 16 | 4.97 | 0.34 | 1.713 / 53.8 | element 9 |
| 17 | -16.154 | 0.27 | air |  |
| 18 | -2.064 | 0.11 | 1.84666 / 23.9 | element 10 |
| 19 | -4.127 | 0.02 | air |  |
| 20 | 1.993 | 0.4 | 1.6968 / 55.5 | element 11 |
| 21 | 8.8 | 0.91 | air |  |
| 22 | 3.283 | 0.11 | 1.80518 / 25.4 | element 12 |
| 23 | 1.23 | 0.29 | air |  |
| 24 | -6.356 | 0.31 | 1.51633 / 64.1 | element 13 |
| 25 | -2.066 | 0.02 | air |  |
| 26 | 1.483 | 0.39 | 1.60311 / 60.7 | element 14 |
| 27 | -132.819 | 0.22 | air |  |
| 28 | infinity | 0.62 | 1.516633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 2.8 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 5.7 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
