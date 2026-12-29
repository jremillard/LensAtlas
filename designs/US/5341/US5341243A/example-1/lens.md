# Zoom lens, 12 elements, 1 to 7.6 mm, f/1.65 to 2.3

- lens: US5341243A/example-1
- source: US5341243A
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.6
- f_number: 1.65 to 2.3
- half_field_deg: 24.4 to 3.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 12
elements with spherical surfaces only. The focal length is 1 to 7.6 mm at f/1.65 to 2.3, with a half
field of 24.4 to 3.4 degrees. The table gives 3 positions.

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
| 1 | 1 | 1.65 | 24.4 | 0.26 | 2.67 | 0.82 | 1.257968 |
| 2 | 4.24 | not given | not given | 2.21 | 0.72 | 0.42 | 1.660877 |
| 3 | 7.6 | 2.3 | 3.4 | 2.77 | 0.17 | 1 | 1.063203 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.869 | 0.138 | 1.80518 / 25.4 | element 1 |
| 2 | 3.741 | 0.759 | 1.51633 / 64.1 | element 2 |
| 3 | -12.767 | 0.037 | air |  |
| 4 | 3.112 | 0.463 | 1.60311 / 60.7 | element 3 |
| 5 | 11.504 | d5 | air |  |
| 6 | 9.688 | 0.111 | 1.6968 / 55.5 | element 4 |
| 7 | 1.091 | 0.412 | air |  |
| 8 | -1.482 | 0.111 | 1.6968 / 55.5 | element 5 |
| 9 | 1.567 | 0.333 | 1.84666 / 23.9 | element 6 |
| 10 | -13.469 | d10 | air |  |
| 11 | infinity | 0.208 | air | stop |
| 12 | 27.33 | 0.463 | 1.63854 / 55.4 | element 7 |
| 13 | -2.14 | 0.084 | air |  |
| 14 | -1.586 | 0.111 | 1.80518 / 25.4 | element 8 |
| 15 | -2.89 | 0.027 | air |  |
| 16 | 2.389 | 0.24 | 1.51633 / 64.1 | element 9 |
| 17 | 8.012 | d17 | air |  |
| 18 | 5.617 | 0.111 | 1.84666 / 23.9 | element 10 |
| 19 | 2.449 | 0.148 | air |  |
| 20 | 14.25 | 0.407 | 1.60311 / 60.7 | element 11 |
| 21 | -2.69 | 0.027 | air |  |
| 22 | 2.808 | 0.37 | 1.51633 / 64.1 | element 12 |
| 23 | -11.298 | 0.74 | air |  |
| 24 | infinity | 0.74 | 1.51633 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 4.24 | mm | 0.017 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 7.6 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
