# Zoom lens, 14 elements, 60.4 to 209.7 mm, f/3.5 to 4.6

- lens: US4662724A/example-8
- source: US4662724A
- example: Example 8, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 60.4 to 209.7
- f_number: 3.5 to 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Telephoto zoom lens". It has 14 elements with
spherical surfaces only. The focal length is 60.4 to 209.7 mm at f/3.5 to 4.6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 60.4 | 3.5 | not given | 0.92 | 25.01 | 3.02 | 35.413957 |
| 2 | 116.5 | 4.1 | not given | 25.39 | 13.86 | 0.98 | 48.579463 |
| 3 | 209.7 | 4.6 | not given | 42.94 | 0.84 | 6.33 | 56.231682 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 158.176 | 1.99 | 1.7495 / 35.2 | element 1 |
| 2 | 59.926 | 7.08 | 1.48749 / 70.2 | element 2 |
| 3 | -531.107 | 0.17 | air |  |
| 4 | 72.515 | 6.47 | 1.48749 / 70.2 | element 3 |
| 5 | -318.82 | d5 | air |  |
| 6 | -375.245 | 1.9 | 1.58144 / 40.8 | element 4 |
| 7 | -93.241 | 1.04 | 1.78797 / 47.5 | element 5 |
| 8 | 35.662 | 5.26 | air |  |
| 9 | -27.871 | 1.04 | 1.5168 / 64.1 | element 6 |
| 10 | 57.365 | 3.11 | 1.86074 / 23 | element 7 |
| 11 | -248.203 | d11 | air |  |
| 12 | 134.364 | 3.54 | 1.53172 / 49.1 | element 8 |
| 13 | -77.169 | 0.17 | air |  |
| 14 | 75.135 | 5.87 | 1.4645 / 65.8 | element 9 |
| 15 | -39.495 | 1.47 | 1.79504 / 28.6 | element 10 |
| 16 | -174.489 | d16 | air |  |
| 17 | 44.64 | 6.56 | 1.51823 / 59 | element 11 |
| 18 | -62.64 | 1.21 | air |  |
| 19 | -59.302 | 1.73 | 1.80518 / 25.4 | element 12 |
| 20 | -110.434 | 43.57 | air |  |
| 21 | -19.816 | 1.99 | 1.74443 / 49.5 | element 13 |
| 22 | -34.439 | 0.09 | air |  |
| 23 | 182.589 | 2.42 | 1.64831 / 33.8 | element 14 |
| 24 | -194.665 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 60.4 | mm | 0.242 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.44 | mm | 0.142 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 116.5 | mm | 0.466 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.63 | mm | 0.195 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 209.7 | mm | 0.839 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 56.29 | mm | 0.225 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
