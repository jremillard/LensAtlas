# Zoom lens, 8 elements, 247.2 to 255 mm

- lens: US4333711A/lens-table-1
- source: US4333711A
- example: Lens table 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 247.2 to 255
- f_number: not given
- half_field_deg: 14.17 to 16.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens for copying". It has 8
elements with spherical surfaces only. The focal length is 247.2 to 255 mm, with a half field of
14.17 to 16.26 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d14 |
|---|---|---|---|---|---|
| 1 | 247.2 | not given | 14.17 | 38.06 | 198.743049 |
| 2 | 255 | not given | 16.26 | 5 | 200.054862 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.943 | 5 | 1.51633 / 64.1 | element 1 |
| 2 | 54.662 | 6.09 | air |  |
| 3 | 54.954 | 9.99 | 1.51112 / 60.5 | element 2 |
| 4 | 81.487 | d4 | air |  |
| 5 | 53.339 | 9.01 | 1.6935 / 53.2 | element 3 |
| 6 | 167.595 | 12.42 | 1.61293 / 37 | element 4 |
| 7 | 41.833 | 7.1 | air |  |
| 8 | 65.07 | 4.5 | 1.60311 / 60.7 | element 5 |
| 9 | 110.597 | 19.91 | air |  |
| 10 | -149.268 | 5 | 1.60311 / 60.7 | element 6 |
| 11 | -76.765 | 5.74 | air |  |
| 12 | -43.201 | 12.51 | 1.57309 / 42.6 | element 7 |
| 13 | -107.943 | 9.07 | 1.6779 / 55.3 | element 8 |
| 14 | -60.832 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 247.2 | mm | 0.989 | printed | lens table of Lens table 1 in text.md |
| f_2 | focal length | position 2 | 255 | mm | 1.02 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
