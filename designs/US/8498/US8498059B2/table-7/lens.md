# Zoom lens, 17 elements, 18.5 to 272.113 mm, f/5.96

- lens: US8498059B2/table-7
- source: US8498059B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 272.113
- f_number: 5.96
- half_field_deg: 11.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Variable power zoom lens". It has 17 elements with
spherical surfaces only. The focal length is 18.5 to 272.113 mm at f/5.96, with a half field of
11.06 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d25 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 5.96 | 11.065 | 1.6189 | 29.8067 | 6.0175 | 38.9985 |
| 2 | 71 | 5.96 | 11.065 | 29.0943 | 12.7906 | 1.7499 | 81.5645 |
| 3 | 272.113 | 5.96 | 11.065 | 62.5 | 2.5 | 1.0675 | 90.1412 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.7431 | 1.5 | 1.90366 / 31.31 | element 1 |
| 2 | 65.7034 | 7.1 | 1.497 / 81.61 | element 2 |
| 3 | -339.9461 | 0.15 | air |  |
| 4 | 62.6704 | 5 | 1.618 / 63.39 | element 3 |
| 5 | 361.5179 | d5 | air |  |
| 6 | 93.3887 | 0.2 | 1.5146 / 49.96 | element 4 |
| 7 | 86.4164 | 1 | 1.883 / 40.8 | element 5 |
| 8 | 14.4958 | 5.3752 | air |  |
| 9 | -31.8736 | 0.8 | 1.788 / 47.49 | element 6 |
| 10 | 47.5561 | 0.15 | air |  |
| 11 | 29.8738 | 4.3324 | 1.84666 / 23.78 | element 7 |
| 12 | -29.8738 | 0.6384 | air |  |
| 13 | -21.5679 | 0.8 | 1.8042 / 46.5 | element 8 |
| 14 | -209.8545 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 30.9383 | 2.687 | 1.618 / 63.39 | element 9 |
| 17 | -127.6458 | 0.15 | air |  |
| 18 | 30 | 2.7661 | 1.48749 / 70.44 | element 10 |
| 19 | -130.9343 | 0.15 | air |  |
| 20 | 38.8497 | 3 | 1.48749 / 70.44 | element 11 |
| 21 | -38.8497 | 0.8 | 1.92286 / 20.88 | element 12 |
| 22 | -182.134 | 1.6853 | air |  |
| 23 | -33.5311 | 0.8 | 1.85135 / 40.1 | element 13 |
| 24 | 18.0734 | 2.4899 | 1.80809 / 22.76 | element 14 |
| 25 | 69.9505 | d25 | air |  |
| 26 | 21.5703 | 4.7476 | 1.59201 / 67.02 | element 15 |
| 27 | -26.61 | 0.15 | air |  |
| 28 | -61.4959 | 1.209 | 1.91082 / 35.25 | element 16 |
| 29 | 22.7924 | 1.1509 | air |  |
| 30 | 63 | 2.5 | 1.64769 / 33.84 | element 17 |
| 31 | -43.122 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 71 | mm | 0.284 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 272.113 | mm | 1.09 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
