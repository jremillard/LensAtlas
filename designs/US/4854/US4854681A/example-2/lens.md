# Zoom lens, 14 elements, 1 to 5.506 mm, f/1.25 to 1.77

- lens: US4854681A/example-2
- source: US4854681A
- example: Example 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.506
- f_number: 1.25 to 1.77
- half_field_deg: 22.2 to 4.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 14 elements with
spherical surfaces only. The focal length is 1 to 5.506 mm at f/1.25 to 1.77, with a half field of
22.2 to 4.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d14 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.25 | 22.2 | 0.115 | 2.466 | 0.129 | 1.275 | 0.393773 |
| 2 | 2.74 | not given | not given | 1.951 | 0.629 | 1.241 | 0.163 | 0.39328 |
| 3 | 5.506 | 1.77 | 4.25 | 2.446 | 0.134 | 0.618 | 0.787 | 0.394527 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.069 | 0.163 | 1.80518 / 25.4 | element 1 |
| 2 | 3.532 | 0.867 | 1.6968 / 55.5 | element 2 |
| 3 | -13.514 | 0.015 | air |  |
| 4 | 3.633 | 0.387 | 1.6968 / 55.5 | element 3 |
| 5 | 9.107 | d5 | air |  |
| 6 | -31.107 | 0.102 | 1.7725 / 49.6 | element 4 |
| 7 | 1.405 | 0.265 | air |  |
| 8 | -1.79 | 0.102 | 1.6968 / 55.5 | element 5 |
| 9 | 1.371 | 0.265 | 1.84666 / 23.9 | element 6 |
| 10 | 29.752 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 5.942 | 0.561 | 1.51633 / 64.1 | element 7 |
| 13 | -1.765 | 0.102 | 1.69895 / 30.1 | element 8 |
| 14 | -2.745 | d14 | air |  |
| 15 | 5.09 | 0.306 | 1.744 / 44.7 | element 9 |
| 16 | -14.084 | 0.174 | air |  |
| 17 | -3.224 | 0.102 | 1.84666 / 23.9 | element 10 |
| 18 | -20.145 | 0.015 | air |  |
| 19 | 2.467 | 0.398 | 1.6968 / 55.5 | element 11 |
| 20 | 10.575 | 1.476 | air |  |
| 21 | 4.184 | 0.112 | 1.80518 / 25.4 | element 12 |
| 22 | 1.381 | 0.184 | air |  |
| 23 | 41.308 | 0.255 | 1.51633 / 64.1 | element 13 |
| 24 | -2.295 | 0.015 | air |  |
| 25 | 1.387 | 0.428 | 1.72 / 50.2 | element 14 |
| 26 | 10.404 | 0.306 | air |  |
| 27 | infinity | 0.561 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 2.74 | mm | 0.011 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 5.506 | mm | 0.022 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints 1.787 for d14 of position 3, a misprint of 0.787: d11 and d14 together are 1.404
  at the other positions, and with 0.787 the image stays where it is. The focal length is then
  5.493; the patent prints 5.506.
