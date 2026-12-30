# Zoom lens, 10 elements, 72 to 195 mm, f/4.1 to 5.7

- lens: US5061053A/example-4
- source: US5061053A
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72 to 195
- f_number: 4.1 to 5.7
- half_field_deg: 17.2 to 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Telephoto zoom lens system". It has 10
elements with spherical surfaces only. The focal length is 72 to 195 mm at f/4.1 to 5.7, with a half
field of 17.2 to 6.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d18 |
|---|---|---|---|---|---|---|
| 1 | 72 | 4.1 | 17.2 | 8.34 | 24.61 | 40.466859 |
| 2 | 135.01 | 4.9 | 8.9 | 31.66 | 11.26 | 53.28027 |
| 3 | 195 | 5.7 | 6.2 | 39.26 | 3 | 66.583803 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.215 | 2.5 | 1.80518 / 25.4 | element 1 |
| 2 | 43.227 | 2.04 | air |  |
| 3 | 45.093 | 9.35 | 1.51633 / 64.1 | element 2 |
| 4 | -196.091 | d4 | air |  |
| 5 | -74.12 | 1.5 | 1.6968 / 55.5 | element 3 |
| 6 | 74.12 | 2.3 | air |  |
| 7 | -77.372 | 1.6 | 1.6968 / 55.5 | element 4 |
| 8 | 28.668 | 3.9 | 1.80518 / 25.4 | element 5 |
| 9 | 152.463 | d9 | air |  |
| 10 | 74.25 | 4.4 | 1.51633 / 64.1 | element 6 |
| 11 | -74.25 | 0.1 | air |  |
| 12 | 43.576 | 5.51 | 1.51633 / 64.1 | element 7 |
| 13 | -43.576 | 1.7 | 1.80518 / 25.4 | element 8 |
| 14 | -556.747 | 27.06 | air |  |
| 15 | 111.6 | 4.54 | 1.66892 / 45 | element 9 |
| 16 | -111.6 | 17.88 | air |  |
| 17 | -26.48 | 1.7 | 1.6779 / 55.3 | element 10 |
| 18 | -75.773 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72 | mm | 0.288 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.46 | mm | 0.162 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 135.01 | mm | 0.54 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 53.29 | mm | 0.213 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 66.58 | mm | 0.266 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
