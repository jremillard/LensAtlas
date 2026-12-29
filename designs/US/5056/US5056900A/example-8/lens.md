# Zoom lens, 13 elements, 1 to 5.7 mm, f/2

- lens: US5056900A/example-8
- source: US5056900A
- example: Example 8, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.7
- f_number: 2
- half_field_deg: 24 to 4.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 1 to 5.7 mm at f/2, with a half field of 24 to 4.5 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 24 | 0.17 | 2.59 | 0.27 | 0.807346 |
| 2 | 3 | 2 | not given | 1.76 | 0.7 | 0.56 | 0.809112 |
| 3 | 5.7 | 2 | 4.5 | 2.31 | 0.56 | 0.15 | 0.809526 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.98 | 0.173 | 1.80518 / 25.4 | element 1 |
| 2 | 3.677 | 0.791 | 1.51633 / 64.1 | element 2 |
| 3 | -10.945 | 0.02 | air |  |
| 4 | 3.01 | 0.458 | 1.60311 / 60.7 | element 3 |
| 5 | 11.966 | d5 | air |  |
| 6 | 7.156 | 0.125 | 1.7725 / 49.6 | element 4 |
| 7 | 1.37 | 0.333 | air |  |
| 8 | -1.793 | 0.111 | 1.6968 / 55.5 | element 5 |
| 9 | 1.793 | 0.305 | 1.84666 / 23.9 | element 6 |
| 10 | 13.585 | d10 | air |  |
| 11 | -1.469 | 0.125 | 1.6968 / 55.5 | element 7 |
| 12 | -2.934 | d12 | air |  |
| 13 | 3.874 | 0.305 | 1.702 / 40.1 | element 8 |
| 14 | -5.142 | 0.208 | air |  |
| 15 | infinity | 0.278 | air | stop |
| 16 | 5.499 | 0.319 | 1.744 / 44.8 | element 9 |
| 17 | -10.325 | 0.138 | air |  |
| 18 | -1.821 | 0.138 | 1.80518 / 25.4 | element 10 |
| 19 | -23.096 | 0.097 | air |  |
| 20 | 3.628 | 0.388 | 1.7725 / 49.6 | element 11 |
| 21 | -3.061 | 0.833 | air |  |
| 22 | 2.701 | 0.319 | 1.71299 / 53.8 | element 12 |
| 23 | -3.168 | 0.069 | air |  |
| 24 | -1.707 | 0.111 | 1.80518 / 25.4 | element 13 |
| 25 | -8.327 | 0.555 | air |  |
| 26 | infinity | 0.833 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 3 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 5.7 | mm | 0.051 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
