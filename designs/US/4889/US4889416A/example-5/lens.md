# Zoom lens, 11 elements, 20.32 to 30.536 mm, f/2.1 to 3.2

- lens: US4889416A/example-5
- source: US4889416A
- example: Example 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 20.32 to 30.536
- f_number: 2.1 to 3.2
- half_field_deg: 11.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Finite distance zoom lens". It has 11
elements with spherical surfaces only. The focal length is 20.32 to 30.536 mm at f/2.1 to 3.2, with
a half field of 11.4 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d21 |
|---|---|---|---|---|---|
| 1 | 20.32 | 2.1 | 11.4 | 18.505 | 14.051163 |
| 2 | 30.536 | 3.2 | 11.4 | 2.623 | 19.912245 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.712 | 1.5 | 1.834 / 37.2 | element 1 |
| 2 | 17.985 | 4.548 | air |  |
| 3 | 21.167 | 2.16 | 1.84666 / 23.9 | element 2 |
| 4 | 48.131 | 1.118 | air |  |
| 5 | -92.443 | 2.3 | 1.7725 / 49.6 | element 3 |
| 6 | 84.489 | d6 | air |  |
| 7 | 319.117 | 1.5 | 1.84666 / 23.9 | element 4 |
| 8 | 40.681 | 2.747 | 1.7725 / 49.6 | element 5 |
| 9 | -65.765 | 0.336 | air |  |
| 10 | 33.373 | 2.076 | 1.834 / 37.2 | element 6 |
| 11 | 83.418 | 0.2 | air |  |
| 12 | 15.49 | 6.269 | 1.804 / 46.6 | element 7 |
| 13 | 81.853 | 1.949 | air |  |
| 14 | 3480.363 | 1.4 | 1.84666 / 23.9 | element 8 |
| 15 | 11.343 | 2.43 | air |  |
| 16 | 25.683 | 1.4 | 1.7552 / 27.5 | element 9 |
| 17 | 18.091 | 2.587 | air |  |
| 18 | 22.316 | 4.808 | 1.8061 / 40.9 | element 10 |
| 19 | -30.523 | 0.627 | air |  |
| 20 | -17.513 | 2 | 1.62004 / 36.3 | element 11 |
| 21 | -29.23 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.32 | mm | 0.0813 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 30.536 | mm | 0.122 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
