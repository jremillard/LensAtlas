# Zoom lens, 11 elements, 39.02 to 102.02 mm, f/4 to 8.2

- lens: US4978204A/example-1
- source: US4978204A
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.02 to 102.02
- f_number: 4 to 8.2
- half_field_deg: 28.7 to 11.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushik Kaisha from the patent "High zoom-ratio zoom lens system
for use in a compact camera". It has 11 elements with spherical surfaces only. The focal length is
39.02 to 102.02 mm at f/4 to 8.2, with a half field of 28.7 to 11.8 degrees. The table gives 3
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
| 1 | 39.02 | 4 | 28.7 | 3.2 | 13.84 | 8.746776 |
| 2 | 70.01 | 6.5 | 16.8 | 8.78 | 5.92 | 30.511985 |
| 3 | 102.02 | 8.2 | 11.8 | 13.93 | 2 | 49.725928 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -69.545 | 1.5 | 1.834 / 37.2 | element 1 |
| 2 | 45.086 | 0 | air |  |
| 3 | 45.086 | 5.36 | 1.58913 / 61.2 | element 2 |
| 4 | -38.751 | 0.1 | air |  |
| 5 | 29.731 | 3.28 | 1.51633 / 64.1 | element 3 |
| 6 | 366.188 | d6 | air |  |
| 7 | -24.887 | 1.2 | 1.83481 / 42.7 | element 4 |
| 8 | 20.863 | 3.15 | 1.80518 / 25.4 | element 5 |
| 9 | -83.189 | 6.54 | air |  |
| 10 | 70.905 | 6.37 | 1.51821 / 65 | element 6 |
| 11 | -11.989 | 1.35 | 1.80518 / 25.4 | element 7 |
| 12 | -22.083 | 0.1 | air |  |
| 13 | 156.086 | 2 | 1.58913 / 61.2 | element 8 |
| 14 | -35.469 | d14 | air |  |
| 15 | -152.335 | 2.99 | 1.80518 / 25.4 | element 9 |
| 16 | -26.975 | 2.69 | air |  |
| 17 | -25.935 | 1.3 | 1.834 / 37.2 | element 10 |
| 18 | 243.658 | 3.85 | air |  |
| 19 | -16.323 | 1.4 | 1.7725 / 49.6 | element 11 |
| 20 | -62.877 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.02 | mm | 0.156 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.73 | mm | 0.0349 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 70.01 | mm | 0.28 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.48 | mm | 0.122 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 102.02 | mm | 0.408 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.6 | mm | 0.198 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
