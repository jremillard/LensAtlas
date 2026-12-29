# Zoom lens, 8 elements, 85 to 80.66 mm, f/2.9 to 3

- lens: US6552857B2/embodiment-15-lens-table-19
- source: US6552857B2
- example: Embodiment 15 lens table 19, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 85 to 80.66
- f_number: 2.9 to 3
- half_field_deg: 14.17 to 14.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Soft-focus lens system". It has 8 elements with
spherical surfaces only. The focal length is 85 to 80.66 mm at f/2.9 to 3, with a half field of
14.17 to 14.87 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 85 | 2.9 | 14.17 | 11.73 | 13.49 | 2.04 | 39.009636 |
| 2 | 84.63 | 2.9 | 14.29 | 11.73 | 1 | 3.64 | 49.886475 |
| 3 | 80.66 | 3 | 14.87 | 3.21 | 15.98 | 2.04 | 39.010531 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.529 | 5.74 | 1.618 / 63.4 | element 1 |
| 2 | 1329.322 | 0.1 | air |  |
| 3 | 57.773 | 3.48 | 1.618 / 63.4 | element 2 |
| 4 | 146.924 | 4.07 | air |  |
| 5 | -152.867 | 1.4 | 1.7293 / 30.7 | element 3 |
| 6 | 69.999 | d6 | air |  |
| 7 | -78.639 | 1.03 | 1.517 / 53.2 | element 4 |
| 8 | 34.758 | 3.12 | air |  |
| 9 | -61.613 | 3.83 | 1.7725 / 49.6 | element 5 |
| 10 | -43.623 | 0.1 | air |  |
| 11 | 43.469 | 6.04 | 1.5924 / 68.3 | element 6 |
| 12 | -65.513 | d12 | air |  |
| 13 | -123.985 | 4.93 | 1.7725 / 49.6 | element 7 |
| 14 | -31.37 | d14 | air |  |
| 15 | -27.441 | 1.17 | 1.66672 / 48.3 | element 8 |
| 16 | 804.045 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 85 | mm | 0.34 | printed | lens table of Embodiment 15 lens table 19 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 15 lens table 19 in text.md |
| f_2 | focal length | position 2 | 84.63 | mm | 0.339 | printed | lens table of Embodiment 15 lens table 19 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 49.89 | mm | 0.2 | printed | lens table of Embodiment 15 lens table 19 in text.md |
| f_3 | focal length | position 3 | 80.66 | mm | 0.323 | printed | lens table of Embodiment 15 lens table 19 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39 | mm | 0.156 | printed | lens table of Embodiment 15 lens table 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
