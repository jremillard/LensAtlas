# Zoom lens, 11 elements, 100 to 172.6 mm, f/4.6 to 5.7

- lens: US4735493A/example-1
- source: US4735493A
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 172.6
- f_number: 4.6 to 5.7
- half_field_deg: 38.6 to 24.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wipe-angle zoom lens system". It
has 11 elements with spherical surfaces only. The focal length is 100 to 172.6 mm at f/4.6 to 5.7,
with a half field of 38.6 to 24.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d11 | d20 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4.6 | 38.6 | 47.839 | 33.603 | 133.544535 |
| 2 | 132.7 | not given | not given | 22.901 | 21.053 | 164.907073 |
| 3 | 172.6 | 5.7 | 24.3 | 6.256 | 12.458 | 201.718523 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 265.468 | 10.57 | 1.62041 / 60.3 | element 1 |
| 2 | 973.382 | 0.35 | air |  |
| 3 | 238.972 | 4.78 | 1.7859 / 44.2 | element 2 |
| 4 | 57.916 | 23.33 | air |  |
| 5 | -445.499 | 4.42 | 1.7725 / 49.6 | element 3 |
| 6 | 103.975 | 7.79 | air |  |
| 7 | 98.234 | 13.03 | 1.80518 / 25.4 | element 4 |
| 8 | 707.914 | d8 | air |  |
| 9 | 229.322 | 11.52 | 1.6779 / 55.3 | element 5 |
| 10 | -87.599 | 4.8 | 1.7552 / 27.5 | element 6 |
| 11 | -276.972 | d11 | air |  |
| 12 | 61.624 | 17.26 | 1.72916 / 54.7 | element 7 |
| 13 | 275.839 | 12.78 | air |  |
| 14 | -163.992 | 3.54 | 1.62041 / 60.3 | element 8 |
| 15 | 73.588 | 1.93 | air |  |
| 16 | 237.758 | 4.09 | 1.834 / 37.2 | element 9 |
| 17 | 50.492 | 11.29 | 1.48749 / 70.1 | element 10 |
| 18 | -67.216 | 0.18 | air |  |
| 19 | 88.401 | 14.16 | 1.72916 / 54.7 | element 11 |
| 20 | 123 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 132.7 | mm | 0.531 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 172.6 | mm | 0.69 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm is usually within or just in front of the rear group
  (surface 12 on) and moves with it.
