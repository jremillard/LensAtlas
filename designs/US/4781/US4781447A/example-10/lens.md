# Zoom lens, 7 elements, 38 to 76 mm, f/3.5 to 7

- lens: US4781447A/example-10
- source: US4781447A
- example: Example 10, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38 to 76
- f_number: 3.5 to 7
- half_field_deg: 29.7 to 16.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Ultra compact zoom lens". It has 7 elements with
spherical surfaces only. The focal length is 38 to 76 mm at f/3.5 to 7, with a half field of 29.7 to
16.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 38 | 3.5 | 29.7 | 12.468 | 1.087 | 7.919647 |
| 2 | not given | not given | not given | 6.01 | 19.965 | 7.90729 |
| 3 | 76 | 7 | 16.3 | 1.444 | 46.622 | 7.908182 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.124 | 2.15 | 1.788 / 47.5 | element 1 |
| 2 | 44.214 | 0.66 | air |  |
| 3 | -54.337 | 0.8 | 1.64328 / 47.9 | element 2 |
| 4 | 12.657 | 5.04 | air |  |
| 5 | 34.314 | 0.75 | 1.84666 / 23.8 | element 3 |
| 6 | 18.546 | 2.7 | 1.741 / 52.6 | element 4 |
| 7 | -25.026 | d7 | air |  |
| 8 | -58.524 | 3.85 | 1.58144 / 40.9 | element 5 |
| 9 | -16.432 | 2.13 | air |  |
| 10 | -14.162 | 1.27 | 1.7725 / 49.6 | element 6 |
| 11 | 151.442 | d11 | air |  |
| 12 | 326.512 | 6.68 | 1.62041 / 60.3 | element 7 |
| 13 | -52.396 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38 | mm | 0.152 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 76 | mm | 0.304 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The table of the spaces is headed by the focal lengths 39.1, 53.7 and 73.7. They belong to
  another example: the spaces give 37.99, 53.72 and 75.95, and this example prints 38 to 76.
- The patent prints no focal length for position 2.
