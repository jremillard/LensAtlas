# Zoom lens, 10 elements, 72 to 195 mm, f/4.1 to 5.6

- lens: US5061053A/example-3
- source: US5061053A
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72 to 195
- f_number: 4.1 to 5.6
- half_field_deg: 17.2 to 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Telephoto zoom lens system". It has 10
elements with spherical surfaces only. The focal length is 72 to 195 mm at f/4.1 to 5.6, with a half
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
| 1 | 72 | 4.1 | 17.2 | 8.41 | 25.36 | 41.620455 |
| 2 | 135 | 4.8 | 8.9 | 30.45 | 11.59 | 54.042491 |
| 3 | 195 | 5.6 | 6.2 | 37.38 | 3 | 67.52927 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.96 | 2.5 | 1.80518 / 25.4 | element 1 |
| 2 | 40.809 | 2.04 | air |  |
| 3 | 42.353 | 9.35 | 1.51633 / 64.1 | element 2 |
| 4 | -191.436 | d4 | air |  |
| 5 | -74.943 | 1.5 | 1.6968 / 55.5 | element 3 |
| 6 | 75.209 | 2.3 | air |  |
| 7 | -77.54 | 1.6 | 1.6968 / 55.5 | element 4 |
| 8 | 28.203 | 3.9 | 1.80518 / 25.4 | element 5 |
| 9 | 130.885 | d9 | air |  |
| 10 | 57.453 | 6.77 | 1.51633 / 64.1 | element 6 |
| 11 | -25.515 | 1.7 | 1.80518 / 25.4 | element 7 |
| 12 | -46.765 | 0.1 | air |  |
| 13 | 49.391 | 3.05 | 1.55963 / 61.2 | element 8 |
| 14 | 201.509 | 33.71 | air |  |
| 15 | 108.777 | 3.6 | 1.58267 / 46.4 | element 9 |
| 16 | -192.015 | 10.42 | air |  |
| 17 | -26.088 | 1.7 | 1.6583 / 53.4 | element 10 |
| 18 | -65.67 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72 | mm | 0.288 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.61 | mm | 0.166 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54.04 | mm | 0.216 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 67.54 | mm | 0.27 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
