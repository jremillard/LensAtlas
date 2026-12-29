# Zoom lens, 11 elements, 71.4 to 204.7 mm, f/4

- lens: US4740063A/example-3
- source: US4740063A
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 71.4 to 204.7
- f_number: 4
- half_field_deg: 17.5 to 5.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto zoom lens system". It
has 11 elements with spherical surfaces only. The focal length is 71.4 to 204.7 mm at f/4, with a
half field of 17.5 to 5.9 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 71.4 | 4 | 17.5 | 2.61 | 33.03 | 16.24 | 55.294955 |
| 2 | 204.7 | 4 | 5.9 | 43.79 | 0.7 | 7.6 | 54.323829 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.928 | 5.87 | 1.51633 / 64.1 | element 1 |
| 2 | 3163.754 | 0.15 | air |  |
| 3 | 74.621 | 2.7 | 1.80518 / 25.4 | element 2 |
| 4 | 46.745 | 9.5 | 1.51633 / 64.1 | element 3 |
| 5 | 270.121 | d5 | air |  |
| 6 | -478.136 | 1.2 | 1.60311 / 60.7 | element 4 |
| 7 | 36.785 | 4.76 | air |  |
| 8 | -44.609 | 1.5 | 1.6968 / 55.5 | element 5 |
| 9 | 41.313 | 4.5 | 1.80518 / 25.4 | element 6 |
| 10 | -751.821 | d10 | air |  |
| 11 | 92.526 | 6.47 | 1.48749 / 70.1 | element 7 |
| 12 | -29.544 | 1.7 | 1.80518 / 25.4 | element 8 |
| 13 | -48.631 | d13 | air |  |
| 14 | 31.661 | 4.85 | 1.48749 / 70.1 | element 9 |
| 15 | 90.635 | 33.59 | air |  |
| 16 | 76.086 | 3.88 | 1.5231 / 50.8 | element 10 |
| 17 | -150.885 | 3.1 | air |  |
| 18 | -25.971 | 1.9 | 1.54072 / 47.2 | element 11 |
| 19 | -93.715 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 55.2 | mm | 0.221 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 204.7 | mm | 0.819 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints one back focus, 55.2, for both ends. The table gives 54.32 at the long end.
