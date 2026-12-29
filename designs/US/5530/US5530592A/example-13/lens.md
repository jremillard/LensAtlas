# Zoom lens, 14 elements, 1 to 10 mm, f/1.6 to 1.7

- lens: US5530592A/example-13
- source: US5530592A
- example: Example 13, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- f_number: 1.6 to 1.7
- half_field_deg: 30 to 3.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 14
elements with spherical surfaces only. The focal length is 1 to 10 mm at f/1.6 to 1.7, with a half
field of 30 to 3.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.6 | 30 | 0.19 | 4.67 | 3.14 | 1.392269 |
| 2 | 3.05 | not given | not given | 2.82 | 1.67 | 2.89 | 2.013403 |
| 3 | 10 | 1.7 | 3.3 | 4.57 | 0.29 | 3.14 | 1.401181 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.083 | 0.346 | 1.80518 / 25.4 | element 1 |
| 2 | 5.692 | 1.538 | 1.60311 / 60.7 | element 2 |
| 3 | -26.824 | 0.038 | air |  |
| 4 | 5.854 | 0.653 | 1.713 / 53.8 | element 3 |
| 5 | 15.975 | d5 | air |  |
| 6 | 9.28 | 0.173 | 1.883 / 40.8 | element 4 |
| 7 | 1.826 | 0.685 | air |  |
| 8 | -2.629 | 0.158 | 1.6968 / 55.5 | element 5 |
| 9 | 2.658 | 0.192 | air |  |
| 10 | 3.057 | 0.403 | 1.84666 / 23.8 | element 6 |
| 11 | 145.551 | d11 | air |  |
| 12 | -13.497 | 0.134 | 1.60311 / 60.7 | element 7 |
| 13 | 4.849 | 0.192 | air |  |
| 14 | -10.238 | 0.384 | 1.60342 / 38 | element 8 |
| 15 | -4.381 | 0.288 | air |  |
| 16 | infinity | 0.288 | air | stop |
| 17 | 4.709 | 0.961 | 1.60342 / 38 | element 9 |
| 18 | -2.543 | 0.173 | 1.7859 / 44.2 | element 10 |
| 19 | -52.529 | d19 | air |  |
| 20 | 24.257 | 0.576 | 1.51633 / 64.2 | element 11 |
| 21 | -5.63 | 0.028 | air |  |
| 22 | 10.997 | 0.211 | 1.80518 / 25.4 | element 12 |
| 23 | 3.332 | 0.961 | 1.48749 / 70.2 | element 13 |
| 24 | -8.681 | 0.028 | air |  |
| 25 | 4.292 | 0.576 | 1.48749 / 70.2 | element 14 |
| 26 | 128.098 | 0.769 | air |  |
| 27 | infinity | 0.384 | 1.51633 / 64.2 |  |
| 28 | infinity | 3.846 | 1.60342 / 38 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 13 in text.md |
| f_2 | focal length | position 2 | 3.05 | mm | 0.0122 | printed | lens table of Example 13 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.051 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
