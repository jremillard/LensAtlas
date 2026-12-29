# Zoom lens, 9 elements, 39 to 63 mm, f/4.1 to 5.6

- lens: US4952038A/example-2
- source: US4952038A
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39 to 63
- f_number: 4.1 to 5.6
- half_field_deg: 28.4 to 18.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system for use in
compact camera". It has 9 elements with spherical surfaces only. The focal length is 39 to 63 mm at
f/4.1 to 5.6, with a half field of 28.4 to 18.9 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d16 | d18 |
|---|---|---|---|---|---|---|
| 1 | 39 | 4.1 | 28.4 | 2.5 | 15.773 | 7.997363 |
| 2 | 63 | 5.6 | 18.9 | 11.124 | 6.279 | 24.046266 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.871 | 1.7 | 1.80518 / 25.4 | element 1 |
| 2 | 15.128 | 0 | air |  |
| 3 | 15.128 | 7.153 | 1.7725 / 49.6 | element 2 |
| 4 | 37.106 | d4 | air |  |
| 5 | -30.522 | 1 | 1.834 / 37.2 | element 3 |
| 6 | 13.594 | 0 | air |  |
| 7 | 13.594 | 1.899 | 1.80518 / 25.4 | element 4 |
| 8 | 26.194 | 0.1 | air |  |
| 9 | 22.915 | 1.84 | 1.6968 / 55.5 | element 5 |
| 10 | -93.592 | 3.45 | air |  |
| 11 | 57.698 | 1.615 | 1.6968 / 55.5 | element 6 |
| 12 | -24.119 | 1.269 | air |  |
| 13 | -11.799 | 1 | 1.80518 / 25.4 | element 7 |
| 14 | -22.851 | 0.299 | air |  |
| 15 | -51.164 | 1.703 | 1.71736 / 29.5 | element 8 |
| 16 | -15.252 | d16 | air |  |
| 17 | -16.633 | 1.7 | 1.6968 / 55.5 | element 9 |
| 18 | -78.091 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 63 | mm | 0.252 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.05 | mm | 0.0962 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
