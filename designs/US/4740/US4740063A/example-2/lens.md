# Zoom lens, 11 elements, 82.3 to 195 mm, f/4.5

- lens: US4740063A/example-2
- source: US4740063A
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 82.3 to 195
- f_number: 4.5
- half_field_deg: 15.2 to 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto zoom lens system". It
has 11 elements with spherical surfaces only. The focal length is 82.3 to 195 mm at f/4.5, with a
half field of 15.2 to 6.2 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 82.3 | 4.5 | 15.2 | 4.61 | 30.9 | 12.77 | 55.363334 |
| 2 | 195 | 4.5 | 6.2 | 38.49 | 1.61 | 8.17 | 55.320084 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.478 | 5.65 | 1.51633 / 64.1 | element 1 |
| 2 | 127.701 | 0.1 | air |  |
| 3 | 70.609 | 2.3 | 1.80518 / 25.4 | element 2 |
| 4 | 46.178 | 1.79 | air |  |
| 5 | 52.891 | 7.67 | 1.51633 / 64.1 | element 3 |
| 6 | -726.894 | d6 | air |  |
| 7 | -91.33 | 1.7 | 1.60311 / 60.7 | element 4 |
| 8 | 50.301 | 3.14 | air |  |
| 9 | -96.401 | 1.5 | 1.60311 / 60.7 | element 5 |
| 10 | 31.589 | 3.8 | 1.80518 / 25.4 | element 6 |
| 11 | 89.234 | d11 | air |  |
| 12 | 47.716 | 1.6 | 1.80518 / 25.4 | element 7 |
| 13 | 29.142 | 0.85 | air |  |
| 14 | 30.02 | 6 | 1.48749 / 70.1 | element 8 |
| 15 | -69.62 | d15 | air |  |
| 16 | 32.644 | 4.13 | 1.48749 / 70.1 | element 9 |
| 17 | 66.865 | 26.19 | air |  |
| 18 | 166.025 | 2.8 | 1.5231 / 50.8 | element 10 |
| 19 | 3473.425 | 14.65 | air |  |
| 20 | -21.112 | 1.9 | 1.54072 / 47.2 | element 11 |
| 21 | -29.07 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.3 | mm | 0.329 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 55.3 | mm | 0.221 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 195 | mm | 0.78 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 55.3 | mm | 0.221 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
