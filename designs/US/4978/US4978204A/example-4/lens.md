# Zoom lens, 11 elements, 39 to 102 mm, f/4 to 8.2

- lens: US4978204A/example-4
- source: US4978204A
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 102
- f_number: 4 to 8.2
- half_field_deg: 28.8 to 11.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushik Kaisha from the patent "High zoom-ratio zoom lens system
for use in a compact camera". It has 11 elements with spherical surfaces only. The focal length is
39 to 102 mm at f/4 to 8.2, with a half field of 28.8 to 11.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 39 | 4 | 28.8 | 3.5 | 13.26 | 8.799962 |
| 2 | 70 | 6.2 | 16.8 | 10.984 | 5.776 | 28.996861 |
| 3 | 102 | 8.2 | 11.8 | 14.458 | 2.302 | 49.286025 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -70 | 1.5 | 1.834 / 37.2 | element 1 |
| 2 | 48.131 | 0.338 | air |  |
| 3 | 43.517 | 5.338 | 1.58913 / 61.2 | element 2 |
| 4 | -43.517 | 0.1 | air |  |
| 5 | 31.486 | 3.153 | 1.58913 / 61.2 | element 3 |
| 6 | 164.56 | d6 | air |  |
| 7 | -25.613 | 1.2 | 1.83481 / 42.7 | element 4 |
| 8 | 21.482 | 3.109 | 1.80518 / 25.4 | element 5 |
| 9 | -83.963 | 6.198 | air |  |
| 10 | 50.639 | 6.7 | 1.51633 / 64.1 | element 6 |
| 11 | -11.927 | 1.35 | 1.80518 / 25.4 | element 7 |
| 12 | -22.599 | 0.1 | air |  |
| 13 | 175.675 | 2 | 1.58913 / 61.2 | element 8 |
| 14 | -35.086 | d14 | air |  |
| 15 | -134.181 | 3.981 | 1.80518 / 25.4 | element 9 |
| 16 | -23.348 | 1.701 | air |  |
| 17 | -23.82 | 1.3 | 1.834 / 37.2 | element 10 |
| 18 | 275.596 | 3.972 | air |  |
| 19 | -15.441 | 1.4 | 1.7725 / 49.6 | element 11 |
| 20 | -60.088 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.8 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 29 | mm | 0.116 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.28 | mm | 0.197 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says only that it is between the second and the third lens group and moves with the
  second, so it is behind surface 14. Examples 1 to 3 have it 1.0 behind that surface.
