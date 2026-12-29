# Zoom lens, 8 elements, 39 to 61 mm, f/4.1 to 5.6

- lens: US4952038A/example-3
- source: US4952038A
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39 to 61
- f_number: 4.1 to 5.6
- half_field_deg: 28.6 to 19.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system for use in
compact camera". It has 8 elements with spherical surfaces only. The focal length is 39 to 61 mm at
f/4.1 to 5.6, with a half field of 28.6 to 19.5 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 39 | 4.1 | 28.6 | 2.531 | 16.662 | 8.302973 |
| 2 | 61 | 5.6 | 19.5 | 10.481 | 7.168 | 23.30364 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.524 | 1.7 | 1.84666 / 23.9 | element 1 |
| 2 | 15 | 0 | air |  |
| 3 | 15 | 8.113 | 1.7725 / 49.6 | element 2 |
| 4 | 39.629 | d4 | air |  |
| 5 | -32.095 | 1 | 1.834 / 37.2 | element 3 |
| 6 | 13.29 | 0 | air |  |
| 7 | 13.29 | 2.025 | 1.68893 / 31.1 | element 4 |
| 8 | -87.745 | 3.403 | air |  |
| 9 | 160.437 | 1.617 | 1.6935 / 53.2 | element 5 |
| 10 | -19.304 | 0.62 | air |  |
| 11 | -10.585 | 1 | 1.80518 / 25.4 | element 6 |
| 12 | -25.845 | 0.236 | air |  |
| 13 | -130.709 | 2.092 | 1.7495 / 35.3 | element 7 |
| 14 | -13.742 | d14 | air |  |
| 15 | -17.099 | 1.7 | 1.6968 / 55.5 | element 8 |
| 16 | -74.413 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.3 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 61 | mm | 0.244 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.3 | mm | 0.0932 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
