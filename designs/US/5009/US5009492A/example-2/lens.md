# Zoom lens, 13 elements, 1 to 5.563 mm, f/1.45 to 1.95

- lens: US5009492A/example-2
- source: US5009492A
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.563
- f_number: 1.45 to 1.95
- half_field_deg: 24.56 to 4.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 1 to 5.563 mm at f/1.45 to 1.95, with a half field of 24.56 to
4.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.45 | 24.56 | 0.1617 | 2.1844 | 1.1459 | 0.827322 |
| 2 | 2.484 | not given | not given | 1.452 | 0.8941 | 0.8664 | 1.107172 |
| 3 | 5.563 | 1.95 | 4.6965 | 2.1853 | 0.1608 | 1.2197 | 0.753909 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.777 | 0.1505 | 1.80518 / 25.4 | element 1 |
| 2 | 3.521 | 0.6129 | 1.51633 / 64.1 | element 2 |
| 3 | -6.819 | 0.0161 | air |  |
| 4 | 2.718 | 0.3763 | 1.65844 / 50.9 | element 3 |
| 5 | 8.507 | d5 | air |  |
| 6 | -18.368 | 0.086 | 1.834 / 37.2 | element 4 |
| 7 | 1.176 | 0.3011 | air |  |
| 8 | -1.536 | 0.086 | 1.60311 / 60.7 | element 5 |
| 9 | 1.536 | 0.2796 | 1.84666 / 23.9 | element 6 |
| 10 | -11.91 | d10 | air |  |
| 11 | 4.133 | 0.2151 | 1.72342 / 38 | element 7 |
| 12 | 119.866 | 0.1075 | air |  |
| 13 | infinity | 0.2151 | air | stop |
| 14 | 8.43 | 0.3871 | 1.72 / 50.2 | element 8 |
| 15 | -2.127 | 0.2492 | air |  |
| 16 | -1.501 | 0.1075 | 1.84666 / 23.9 | element 9 |
| 17 | -6.31 | 0.0161 | air |  |
| 18 | 1.521 | 0.2473 | 1.65844 / 50.9 | element 10 |
| 19 | 1.896 | d19 | air |  |
| 20 | 3.908 | 0.086 | 1.84666 / 23.9 | element 11 |
| 21 | 1.717 | 0.1559 | air |  |
| 22 | 13.508 | 0.3011 | 1.51633 / 64.1 | element 12 |
| 23 | -2.828 | 0.0161 | air |  |
| 24 | 1.998 | 0.4409 | 1.6968 / 55.5 | element 13 |
| 25 | -5.565 | 0.5376 | air |  |
| 26 | infinity | 0.6452 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 2.484 | mm | 0.00994 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 5.563 | mm | 0.0223 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
