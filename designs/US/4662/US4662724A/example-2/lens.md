# Zoom lens, 15 elements, 60.4 to 209.7 mm, f/3.5 to 4.6

- lens: US4662724A/example-2
- source: US4662724A
- example: Example 2, in text.md
- type: zoom lens
- elements: 15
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

A zoom lens by Nippon Kogaku K. K. from the patent "Telephoto zoom lens". It has 15 elements with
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

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 60.4 | 3.5 | not given | 1.19 | 25.19 | 2.7 | 35.499467 |
| 2 | 112.6 | 4.1 | not given | 25.03 | 14.57 | 1.4 | 47.411292 |
| 3 | 209.7 | 4.6 | not given | 43.09 | 0.83 | 6.12 | 56.408716 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 158.169 | 1.47 | 1.7495 / 35.2 | element 1 |
| 2 | 59.886 | 7.33 | 1.48749 / 70.2 | element 2 |
| 3 | -531.004 | 0.17 | air |  |
| 4 | 73.017 | 6.9 | 1.48749 / 70.2 | element 3 |
| 5 | -309.35 | d5 | air |  |
| 6 | -207.292 | 1.99 | 1.69895 / 30.1 | element 4 |
| 7 | -77.138 | 0.78 | 1.78797 / 47.5 | element 5 |
| 8 | 37.73 | 5.18 | air |  |
| 9 | -29.051 | 0.78 | 1.5168 / 64.1 | element 6 |
| 10 | 59.175 | 3.54 | 1.90837 / 23.2 | element 7 |
| 11 | -480.76 | d11 | air |  |
| 12 | 115.19 | 3.28 | 1.53172 / 49.1 | element 8 |
| 13 | -90.119 | 0.17 | air |  |
| 14 | 80.274 | 5.87 | 1.4645 / 65.8 | element 9 |
| 15 | -38.665 | 1.29 | 1.79504 / 28.6 | element 10 |
| 16 | -143.882 | d16 | air |  |
| 17 | 46.938 | 4.49 | 1.56883 / 56 | element 11 |
| 18 | -157.775 | 3.37 | air |  |
| 19 | -260.723 | 2.5 | 1.4645 / 65.8 | element 12 |
| 20 | -65.925 | 1.21 | air |  |
| 21 | -62.876 | 1.38 | 1.80518 / 25.4 | element 13 |
| 22 | -169.462 | 39.864 | air |  |
| 23 | -19.804 | 1.99 | 1.713 / 54 | element 14 |
| 24 | -35.74 | 0.09 | air |  |
| 25 | 134.054 | 2.42 | 1.64831 / 33.8 | element 15 |
| 26 | -196.037 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 60.4 | mm | 0.242 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.53 | mm | 0.142 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 112.6 | mm | 0.45 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.45 | mm | 0.19 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 209.7 | mm | 0.839 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 56.48 | mm | 0.226 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
