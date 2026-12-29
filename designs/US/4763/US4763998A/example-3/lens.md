# Zoom lens, 13 elements, 1 to 5.52 mm, f/1.4 to 1.75

- lens: US4763998A/example-3
- source: US4763998A
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.52
- f_number: 1.4 to 1.75
- half_field_deg: 25.75 to 5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 13 elements with
spherical surfaces only. The focal length is 1 to 5.52 mm at f/1.4 to 1.75, with a half field of
25.75 to 5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d16 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 25.75 | 0.256 | 2.7509 | 1.6594 | 0.4578 | 0.498518 |
| 2 | 2.59 | not given | not given | 1.7018 | 1.3051 | 0.9502 | 1.1671 | 0.498474 |
| 3 | 5.52 | 1.75 | 5 | 2.4156 | 0.5914 | 0.1374 | 1.9798 | 0.498427 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.1717 | 0.1928 | 1.80518 / 25.4 | element 1 |
| 2 | 5.0971 | 0.6506 | 1.60311 / 60.7 | element 2 |
| 3 | -10.0692 | 0.0181 | air |  |
| 4 | 3.2671 | 0.3614 | 1.62299 / 58.2 | element 3 |
| 5 | 6.324 | d5 | air |  |
| 6 | -14.6297 | 0.1205 | 1.7725 / 49.6 | element 4 |
| 7 | 1.9562 | 0.346 | air |  |
| 8 | -3.0111 | 0.1205 | 1.6968 / 55.5 | element 5 |
| 9 | 2.0179 | 0.4217 | 1.84666 / 23.9 | element 6 |
| 10 | 104.2199 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 11.7622 | 0.3855 | 1.713 / 53.8 | element 7 |
| 13 | -3.9049 | 0.0181 | air |  |
| 14 | 3.8392 | 0.5542 | 1.6968 / 55.5 | element 8 |
| 15 | -2.9425 | 0.1205 | 1.84666 / 23.9 | element 9 |
| 16 | -47.3102 | d16 | air |  |
| 17 | -2.2482 | 0.1205 | 1.60311 / 60.7 | element 10 |
| 18 | 36.2018 | 0.8447 | air |  |
| 19 | 6.7139 | 0.5181 | 1.6968 / 55.5 | element 11 |
| 20 | -3.3161 | 0.0181 | air |  |
| 21 | 2.5036 | 0.1205 | 1.84666 / 23.9 | element 12 |
| 22 | 1.4558 | 0.1743 | air |  |
| 23 | 2.3658 | 0.5181 | 1.7725 / 49.6 | element 13 |
| 24 | -11.5514 | 0.6024 | air |  |
| 25 | infinity | 0.6627 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 2.59 | mm | 0.0104 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 5.52 | mm | 0.0221 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
