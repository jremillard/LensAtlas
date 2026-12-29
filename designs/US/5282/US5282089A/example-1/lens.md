# Zoom lens, 14 elements, 5.97 to 56.3 mm, f/1.2 to 1.7

- lens: US5282089A/example-1
- source: US5282089A
- example: Example 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.97 to 56.3
- f_number: 1.2 to 1.7
- half_field_deg: 26.7 to 2.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 14 elements with
spherical surfaces only. The focal length is 5.97 to 56.3 mm at f/1.2 to 1.7, with a half field of
26.7 to 2.9 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 5.97 | 1.2 | 26.7 | 0.86 | 23.25 | 4.96 | 4.901546 |
| 2 | 56.3 | 1.7 | 2.9 | 24.08 | 4.2 | 0.79 | 4.894436 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.562 | 1.5 | 1.80518 / 25.4 | element 1 |
| 2 | 30.517 | 8.02 | 1.62041 / 60.3 | element 2 |
| 3 | -451.012 | 0.1 | air |  |
| 4 | 30.134 | 4.58 | 1.7725 / 49.6 | element 3 |
| 5 | 98.137 | d5 | air |  |
| 6 | 52.445 | 1.2 | 1.804 / 46.6 | element 4 |
| 7 | 7.519 | 3.85 | air |  |
| 8 | -16.739 | 1.2 | 1.7725 / 49.6 | element 5 |
| 9 | 37.727 | 0.1 | air |  |
| 10 | 18.98 | 2.08 | 1.84666 / 23.9 | element 6 |
| 11 | -80.922 | d11 | air |  |
| 12 | -23.3 | 1.2 | 1.6968 / 55.5 | element 7 |
| 13 | -382.905 | d13 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 15 | infinity | 3.8 | air |  |
| 16 | 78 | 4.36 | 1.7725 / 49.6 | element 8 |
| 17 | -23.725 | 0.1 | air |  |
| 18 | 20.382 | 4.39 | 1.51633 / 64.1 | element 9 |
| 19 | -65 | 2.49 | air |  |
| 20 | -20.65 | 1.2 | 1.84666 / 23.9 | element 10 |
| 21 | infinity | 0.1 | air |  |
| 22 | 11.652 | 4.64 | 1.51633 / 64.1 | element 11 |
| 23 | 102.957 | 3.93 | air |  |
| 24 | 29.21 | 1.2 | 1.834 / 37.2 | element 12 |
| 25 | 7.6 | 1.33 | air |  |
| 26 | 15.243 | 2.31 | 1.51633 / 64.1 | element 13 |
| 27 | -44.7 | 0.1 | air |  |
| 28 | 24.854 | 2.05 | 1.51633 / 64.1 | element 14 |
| 29 | -29.92 | 1 | air |  |
| 30 | infinity | 4.7 | 1.49782 / 66.8 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.9 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 56.3 | mm | 0.225 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4.9 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
