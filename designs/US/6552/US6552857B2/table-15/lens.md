# Zoom lens, 8 elements, 123.31 to 119.04 mm, f/2.9 to 3

- lens: US6552857B2/table-15
- source: US6552857B2
- example: Table 15, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 123.31 to 119.04
- f_number: 2.9 to 3
- half_field_deg: 15.58 to 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Soft-focus lens system". It has 8 elements with
spherical surfaces only. The focal length is 123.31 to 119.04 mm at f/2.9 to 3, with a half field of
15.58 to 16.1 degrees. The table gives 3 positions.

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
| 1 | 123.31 | 2.9 | 15.58 | 24.7 | 20.5 | 2.74 | 59.118991 |
| 2 | 122.56 | 2.9 | 15.76 | 24.7 | 3.61 | 5.04 | 73.726776 |
| 3 | 119.04 | 3 | 16.1 | 16.7 | 23.39 | 2.74 | 59.106224 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.484 | 7.7 | 1.618 / 63.4 | element 1 |
| 2 | -1080.03 | 0.1 | air |  |
| 3 | 59.633 | 5.78 | 1.618 / 63.4 | element 2 |
| 4 | 132.321 | 1.84 | air |  |
| 5 | 1123.68 | 2.04 | 1.6398 / 34.5 | element 3 |
| 6 | 67 | d6 | air |  |
| 7 | -44.744 | 1.5 | 1.54072 / 47.2 | element 4 |
| 8 | 72 | 4.37 | air |  |
| 9 | -72.95 | 2.82 | 1.7725 / 49.6 | element 5 |
| 10 | -49.229 | 0.1 | air |  |
| 11 | 75 | 7.98 | 1.5924 / 68.3 | element 6 |
| 12 | -60 | d12 | air |  |
| 13 | -144 | 5.46 | 1.7725 / 49.6 | element 7 |
| 14 | -43.709 | d14 | air |  |
| 15 | -37.98 | 1.7 | 1.66672 / 48.3 | element 8 |
| 16 | -1020.662 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 123.31 | mm | 0.493 | printed | lens table of Table 15 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 59.13 | mm | 0.237 | printed | lens table of Table 15 in text.md |
| f_2 | focal length | position 2 | 122.56 | mm | 0.49 | printed | lens table of Table 15 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 73.71 | mm | 0.295 | printed | lens table of Table 15 in text.md |
| f_3 | focal length | position 3 | 119.04 | mm | 0.476 | printed | lens table of Table 15 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 59.11 | mm | 0.236 | printed | lens table of Table 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
