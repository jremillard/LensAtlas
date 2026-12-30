# Zoom lens, 17 elements, 100 to 383 mm, f/5.6

- lens: US4752121A/example-3
- source: US4752121A
- example: Example 3, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 383
- f_number: 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 17 elements with spherical
surfaces only. The focal length is 100 to 383 mm at f/5.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d14 | d19 |
|---|---|---|---|---|---|---|
| 1 | 100 | 5.6 | not given | 12.028 | 58.005 | 29.022 |
| 2 | 214 | 5.6 | not given | 59.129 | 34.969 | 4.957 |
| 3 | 383 | 5.6 | not given | 77.356 | 0.826 | 20.873 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.09 | 7.07 | 1.51633 / 64.1 | element 1 |
| 2 | -903.63 | 0.19 | air |  |
| 3 | 75.05 | 1.96 | 1.80518 / 25.4 | element 2 |
| 4 | 52.73 | 0.25 | air |  |
| 5 | 52.65 | 11.78 | 1.48749 / 70.1 | element 3 |
| 6 | 973.29 | 1.58 | air |  |
| 7 | 470.33 | 2.16 | 1.51633 / 64.1 | element 4 |
| 8 | 74.28 | 3.24 | 1.5927 / 35.3 | element 5 |
| 9 | 109.87 | d9 | air |  |
| 10 | -389.55 | 1.57 | 1.6968 / 55.5 | element 6 |
| 11 | 53.95 | 3.46 | air |  |
| 12 | -60.06 | 1.47 | 1.6968 / 55.5 | element 7 |
| 13 | 54.48 | 3.43 | 1.80518 / 25.4 | element 8 |
| 14 | -796.3 | d14 | air |  |
| 15 | 155.04 | 3.73 | 1.51633 / 64.1 | element 9 |
| 16 | -77.37 | 0.19 | air |  |
| 17 | -697.13 | 4.42 | 1.51633 / 64.1 | element 10 |
| 18 | -50.21 | 1.67 | 1.8061 / 40.9 | element 11 |
| 19 | -183.55 | d19 | air |  |
| 20 | 39.58 | 3.51 | 1.61375 / 56.4 | element 12 |
| 21 | 77.3 | 1.27 | air |  |
| 22 | 49.8 | 1.92 | 1.80518 / 25.4 | element 13 |
| 23 | 26.47 | 3.89 | 1.62606 / 39.2 | element 14 |
| 24 | 67.58 | 43.47 | air |  |
| 25 | 82.22 | 2.92 | 1.51633 / 64.1 | element 15 |
| 26 | -149.39 | 2.13 | air |  |
| 27 | -36.02 | 1.42 | 1.7725 / 49.6 | element 16 |
| 28 | 67.04 | 4.37 | 1.6727 / 32.1 | element 17 |
| 29 | -91.14 | 69.49 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 214 | mm | 0.856 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 383 | mm | 1.53 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
