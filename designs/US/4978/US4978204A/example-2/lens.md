# Zoom lens, 11 elements, 39 to 102.04 mm, f/4 to 8.2

- lens: US4978204A/example-2
- source: US4978204A
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 102.04
- f_number: 4 to 8.2
- half_field_deg: 28.7 to 11.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushik Kaisha from the patent "High zoom-ratio zoom lens system
for use in a compact camera". It has 11 elements with spherical surfaces only. The focal length is
39 to 102.04 mm at f/4 to 8.2, with a half field of 28.7 to 11.8 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 39 | 4 | 28.7 | 3.2 | 13.82 | 8.891005 |
| 2 | 69.98 | 6.5 | 16.8 | 8.93 | 6.56 | 29.716901 |
| 3 | 102.04 | 8.2 | 11.8 | 12.82 | 3.07 | 49.394755 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -81.208 | 1.5 | 1.834 / 37.2 | element 1 |
| 2 | 36.83 | 0.5 | air |  |
| 3 | 33.534 | 5.52 | 1.51633 / 64.1 | element 2 |
| 4 | -38.625 | 0.1 | air |  |
| 5 | 30.331 | 3.18 | 1.62041 / 60.3 | element 3 |
| 6 | 250.834 | d6 | air |  |
| 7 | -25.364 | 1.2 | 1.83481 / 42.7 | element 4 |
| 8 | 20.031 | 3.24 | 1.80518 / 25.4 | element 5 |
| 9 | -79.76 | 7.16 | air |  |
| 10 | 69.379 | 5.67 | 1.51821 / 65 | element 6 |
| 11 | -11.998 | 1.35 | 1.80518 / 25.4 | element 7 |
| 12 | -22.095 | 0.1 | air |  |
| 13 | 145.924 | 2 | 1.58913 / 61.2 | element 8 |
| 14 | -36.5 | d14 | air |  |
| 15 | -101.608 | 3.04 | 1.80518 / 25.4 | element 9 |
| 16 | -23.884 | 1.99 | air |  |
| 17 | -24.348 | 1.3 | 1.834 / 37.2 | element 10 |
| 18 | 341.863 | 3.84 | air |  |
| 19 | -15.639 | 1.4 | 1.7725 / 49.6 | element 11 |
| 20 | -62.435 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.9 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 69.98 | mm | 0.28 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 29.74 | mm | 0.119 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 102.04 | mm | 0.408 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.44 | mm | 0.198 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
