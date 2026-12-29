# Zoom lens, 13 elements, 1 to 5.52 mm, f/1.4 to 2

- lens: US4763998A/example-6
- source: US4763998A
- example: Example 6, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.52
- f_number: 1.4 to 2
- half_field_deg: 22.8 to 4.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 13 elements with
spherical surfaces only. The focal length is 1 to 5.52 mm at f/1.4 to 2, with a half field of 22.8
to 4.4 degrees. The table gives 3 positions.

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
| 1 | 1 | 1.4 | 22.8 | 0.1181 | 2.6191 | 1.2408 | 0.4 | 0.857545 |
| 2 | 2.73 | not given | not given | 1.4339 | 1.3033 | 0.6733 | 0.9675 | 0.85758 |
| 3 | 5.52 | 2 | 4.4 | 2.01 | 0.7273 | 0.0979 | 1.5429 | 0.8575 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.4504 | 0.2895 | 1.7725 / 49.6 | element 1 |
| 2 | 10.8059 | 0.0158 | air |  |
| 3 | 4.895 | 0.1895 | 1.80518 / 25.4 | element 2 |
| 4 | 2.2143 | 0.5263 | 1.7725 / 49.6 | element 3 |
| 5 | 26.9677 | d5 | air |  |
| 6 | -7.8906 | 0.1053 | 1.7859 / 44.2 | element 4 |
| 7 | 1.6429 | 0.2794 | air |  |
| 8 | -2.8976 | 0.0947 | 1.60311 / 60.7 | element 5 |
| 9 | 1.6441 | 0.3316 | 1.84666 / 23.9 | element 6 |
| 10 | 7.6211 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 8.4797 | 0.3895 | 1.65844 / 50.9 | element 7 |
| 13 | -2.8606 | 0.0158 | air |  |
| 14 | 2.6423 | 0.5368 | 1.65844 / 50.9 | element 8 |
| 15 | -2.5323 | 0.1053 | 1.84666 / 23.9 | element 9 |
| 16 | 1449.2905 | d16 | air |  |
| 17 | -1.9317 | 0.1053 | 1.51633 / 64.1 | element 10 |
| 18 | 9.4622 | 0.7647 | air |  |
| 19 | 63.0253 | 0.3684 | 1.65844 / 50.9 | element 11 |
| 20 | -2.2605 | 0.0158 | air |  |
| 21 | 2.3409 | 0.1053 | 1.84666 / 23.9 | element 12 |
| 22 | 1.2711 | 0.1499 | air |  |
| 23 | 2.4216 | 0.4 | 1.6968 / 55.5 | element 13 |
| 24 | -5.2788 | 0.2105 | air |  |
| 25 | infinity | 0.5789 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 2.73 | mm | 0.0109 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 5.52 | mm | 0.0221 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
